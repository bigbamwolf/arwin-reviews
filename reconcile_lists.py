"""Keep data.js lists 1:1 with Boss's live Letterboxd lists.

autosync keys lists by slug. Renaming a list on Letterboxd changes its slug, so the
renamed list came in as a NEW row and the old row stayed forever. By Dec 29 2026 the
site showed 897 lists against 799 on Letterboxd (254 stale rows, 156 live lists missing).

Letterboxd answers an old slug with a 301 to the new one and a deleted list with 404,
so each stored slug is probed without following redirects:
  200 keep, 301 rename to the target (or drop if the target row already exists), 404 drop.

Run standalone (python3 reconcile_lists.py [--add slug,slug]) or via autosync, which
calls run(LB, pm) at most once a day.
"""
import html
import json
import os
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import autosync as A

BASE = "https://" + "letterboxd.com/%s/list/%s/"


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


_opener = urllib.request.build_opener(_NoRedirect)


def probe(slug):
    url = BASE % (A.HANDLE, slug)
    for _ in range(4):
        req = urllib.request.Request(url, method="HEAD",
                                     headers={"User-Agent": A.UA, "Referer": "https://" + "letterboxd.com/"})
        try:
            with _opener.open(req, timeout=30) as r:
                code = r.status
        except urllib.error.HTTPError as e:
            code, loc = e.code, e.headers.get("Location")
            if code in (301, 302, 308) and loc:
                url = urllib.request.urljoin(url, loc)
                continue
        else:
            loc = None
        m = re.search(r"/list/([^/]+)/", url)
        return code, (m.group(1) if m else slug)
    return 0, slug


def page_meta(slug):
    h = A.get(BASE % (A.HANDLE, slug))
    t = re.search(r'og:title" content="([^"]*)"', h)
    b = re.search(r'<div class="body-text[^"]*"[^>]*>(.*?)</div>', h, re.S)
    blurb = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", b.group(1)))).strip() if b else ""
    return (html.unescape(t.group(1)) if t else slug.replace("-", " ").title()), blurb[:240]


def build(slug, pm):
    title, blurb = page_meta(slug)
    films, cover = A.fetch_list_full(slug, "", pm)
    ym = re.search(r"((?:19|20)\d{2})", slug)
    return {"slug": slug, "title": title, "cat": A.categorize(slug, title), "blurb": blurb,
            "tags": [], "count": len(films), "year": int(ym.group(1)) if ym else None,
            "cover": cover, "films": films, "partial": len(films) == 0}


def run(LB, pm, add=()):
    lists = LB["lists"]
    with ThreadPoolExecutor(8) as ex:
        res = dict(zip([l["slug"] for l in lists], ex.map(probe, [l["slug"] for l in lists])))
    if any(c == 0 or c in (403, 429) or c >= 500 for c, _ in res.values()):
        bad = sum(1 for c, _ in res.values() if c == 0 or c in (403, 429) or c >= 500)
        if bad > len(lists) * 0.05:
            print("reconcile: %d probes blocked or failed, skipping to avoid wrong deletes" % bad)
            return 0, 0, 0
    keep, renamed, dropped = [], 0, 0
    have = {s for s, (c, t) in res.items() if c == 200 and t == s}
    for l in lists:
        code, target = res[l["slug"]]
        if code == 200 and target == l["slug"]:
            if (l.get("title") or "").startswith("Letterboxd"):
                try:
                    l["title"], l["blurb"] = page_meta(target)
                    print("[TITLE] %s -> %s" % (target, l["title"]))
                except Exception:
                    pass
            keep.append(l)
        elif code == 200 and target not in have:
            print("[RENAME] %s -> %s" % (l["slug"], target))
            have.add(target)
            try:
                keep.append(build(target, pm))
            except Exception as e:
                print("  rebuild failed (%s), keeping old row under new slug" % e)
                l["slug"] = target
                keep.append(l)
            renamed += 1
        elif code in (200, 404, 410):
            print("[DROP] %s (%s%s)" % (l["slug"], code, " dup of " + target if code == 200 else ""))
            dropped += 1
        else:
            keep.append(l)
    added = 0
    for s in add:
        if s and s not in have:
            print("[ADD] %s" % s)
            keep.insert(0, build(s, pm))
            have.add(s)
            added += 1
    if renamed or dropped:
        rp = os.path.join(A.SITE, "list_renames.json")
        rmap = json.load(open(rp)) if os.path.exists(rp) else {}
        for s, (c, t) in res.items():
            if c == 200 and t != s:
                rmap[s] = t
        json.dump(rmap, open(rp, "w"), indent=0, sort_keys=True)
    LB["lists"] = keep
    LB["stats"]["lists"] = len(keep)
    LB["stats"]["listCats"] = sorted({l["cat"] for l in keep})
    return renamed, dropped, added


if __name__ == "__main__":
    add = []
    if "--add" in sys.argv:
        add = [s.strip() for s in sys.argv[sys.argv.index("--add") + 1].split(",")]
    LB = A.load_js("data.js", "LB")
    pm_path = os.path.join(A.SITE, "posters_map.json")
    pm = json.load(open(pm_path)) if os.path.exists(pm_path) else {}
    before = len(LB["lists"])
    r, d, a = run(LB, pm, add)
    A.write_js("data.js", "LB", LB)
    print("reconcile: %d -> %d lists (renamed %d, dropped %d, added %d)" % (before, len(LB["lists"]), r, d, a))
