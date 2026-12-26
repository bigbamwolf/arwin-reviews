# Poster audit against Letterboxd, December 26 2026

Rule from Boss, December 26 2026: Letterboxd is the only source for film facts. OMDb is retired because it looks a film up by title plus year and returns a different film of the same name.

## What was checked

* Every film in `posters_map.json` (1,384 at the start, 1,392 after tonight's autosync added 8 Letterboxd RSS posters).
* Each film was resolved to its Letterboxd slug through Boss's own log in `letterboxd-truth/truth.json`, never by a title search on an outside database.
* The Letterboxd poster of that slug was downloaded and compared with the local file in `img/` by perceptual hash (dHash 256 bit, pHash, grayscale and color thumbnail correlation).
* Identity was then settled with the strongest proof available: the picture matches Letterboxd, or the old OMDb row that produced the poster carries the same IMDb id as the Letterboxd page (right film), or a different IMDb id (wrong film). Posters with no record of origin were looked at by eye, one by one, on side by side sheets.

## Counts

| Result | Films |
|---|---|
| Same artwork as Letterboxd | 558 |
| Right film, same art in another crop or with the credits block | 192 |
| Right film, other artwork than today's Letterboxd default | 620 |
| Letterboxd sourced, an older Letterboxd default | 3 |
| WRONG FILM, replaced with the Letterboxd poster | 17 |
| Identity could not be confirmed by eye, replaced to be safe | 1 |
| No Letterboxd slug in Boss's log, not checked | 1 |
| Total | 1,392 |

The one film with no slug is `Game of Thrones The IMAX Experience|2015`. It is not in the Letterboxd log, so there is nothing to compare it with.

## Replaced posters (18)

Originals are in `img_omdb_quarantine_20261226/` under the same file name. Thumbnails in `img/t/` were regenerated for all 18, the old thumbnails are in `img_omdb_quarantine_20261226/t/`.

| Film | Year | What the old file was | New poster | Old size | New size |
|---|---|---|---|---|---|
| Alive in Joburg | 2005 | local file is the District 9 poster | Letterboxd slug `alive-in-joburg`, director Neill Blomkamp | 1000x1500 | 1000x1500 |
| Black Mirror: Eulogy | 2025 | local file is the Black Mirror: Plaything poster | Letterboxd slug `black-mirror-eulogy`, director Christopher Barrett, Luke Taylor | 1000x1499 | 640x800 |
| Butterfly | 2024 | OMDb matched another title: Butterfly, director Shelley Roxanne, tt35672512. Letterboxd film is tt30970587, director Florence Miailhe | Letterboxd slug `butterfly-2024-1`, director Florence Miailhe | 1000x1399 | 1000x1500 |
| Colony | 2026 | could not confirm by eye that the local teaser art is the Yeon Sang-ho film | Letterboxd slug `colony-2026`, director Yeon Sang-ho | 600x900 | 1000x1500 |
| Curve | 2016 | local file is the 2015 feature Curve (Julianne Hough), the logged film is the 2016 short by Tim Egan | Letterboxd slug `curve-2016`, director Tim Egan | 640x960 | 569x854 |
| Déjà Vu | 2006 | OMDb matched another title: Déjà Vu, director Carlos Alberto Gomes, tt5649074. Letterboxd film is tt0453467, director Tony Scott | Letterboxd slug `deja-vu`, director Tony Scott | 434x576 | 1000x1500 |
| I Am Not a Robot | 2017 | local file is the I Am Mother poster | Letterboxd slug `i-am-not-a-robot`, director Jung Dae-yoon | 1400x2100 | 1000x1500 |
| Insidious | 2010 | OMDb matched another Insidious (director Brian Caunter, tt1737184). Replaced earlier today, thumbnail fixed in this run | Letterboxd slug `insidious`, director James Wan | 1000x1294 | 1000x1500 |
| Loop | 2020 | local file is Hurok (Hungarian film Loop, 2016), the logged film is the Pixar short | Letterboxd slug `loop-2020-1`, director Erica Milsom | 644x928 | 500x750 |
| Monsters vs Aliens | 2009 | local file is Monsters vs Aliens: Mutant Pumpkins from Outer Space, the TV special | Letterboxd slug `monsters-vs-aliens`, director Rob Letterman, Conrad Vernon | 714x1007 | 1000x1500 |
| Primate | 2025 | local file is an unrelated poster (Do Primate Infants Cry?) | Letterboxd slug `primate-2025`, director Johannes Roberts | 1000x1519 | 1000x1500 |
| Sanib | 2003 | local file is a photo of a woman, not a film poster | Letterboxd slug `sanib`, director Celso Ad. Castillo | 500x666 | 500x750 |
| Sherlock: The Hounds of Baskerville | 2012 | local file is a Conan Doyle book cover of The Hound of the Baskervilles | Letterboxd slug `sherlock-the-hounds-of-baskerville`, director Paul McGuigan | 500x787 | 666x1000 |
| Sherlock: The Lying Detective | 2017 | local file is The Return of Sherlock Holmes (Jeremy Brett series) | Letterboxd slug `sherlock-the-lying-detective`, director Nick Hurran | 600x900 | 1000x1500 |
| Star Wars: The Clone Wars | 2008 | OMDb matched another title: Star Wars: The Clone Wars, director N/A, tt0458290. Letterboxd film is tt1185834, director Dave Filoni. The file was the TV series poster, the logged film is the 2008 feature | Letterboxd slug `star-wars-the-clone-wars`, director Dave Filoni | 1000x1481 | 1000x1500 |
| Star Wars: The Force Awakens | 2015 | OMDb matched another title: Star Wars: The Force Awakens, director N/A, tt29895037. Letterboxd film is tt2488496, director J.J. Abrams. The file was the audiobook cover | Letterboxd slug `star-wars-the-force-awakens`, director J.J. Abrams | 1000x1156 | 1000x1500 |
| Stranger Things 5: The Finale | 2025 | local file is the Downton Abbey: The Grand Finale poster | Letterboxd slug `stranger-things-5-the-finale`, director Matt Duffer, Ross Duffer | 2000x3000 | 900x1350 |
| The Flu | 2013 | local file is The Flu That Killed 50 Million, a documentary | Letterboxd slug `the-flu`, director Kim Sung-soo | 500x750 | 1000x1500 |

## Right film, other artwork (620) and art variants (192)

These were NOT replaced. They are the correct film. The June 1 2026 batch took IMDb's poster, which often carries the credits block or an older key art, while Letterboxd shows a clean or newer one. Swapping them is a look change across about half the site, so it is left as a decision. The full list with every measurement is in `state/lb_poster_audit_20261226/results.json`. One command swaps all 620 and keeps the originals in the same quarantine folder:

    /usr/bin/python3 lb_poster_audit.py apply --write --all-art

## MARQUEE cards that carried a replaced poster

### Staged list carousels, re-rendered (4)

| Queue id | Wrong film slide | Result |
|---|---|---|
| `list-domhnall-gleeson-ranked-redhead-stress-secret` | Star Wars: The Force Awakens | Re-rendered, 13 cards before and after, top 3 match the caption |
| `list-father-and-son-cinema-i-am-your-father-now` | Star Wars: The Force Awakens | Re-rendered, 20 cards before and after, top 3 match the caption |
| `list-my-tony-scott-ranking-denzel-five-times-throttle` | Deja Vu | Re-rendered, 8 cards before and after. Open item below |
| `list-star-wars-ranked-space-family-drama-with` | The Force Awakens and The Clone Wars | Re-rendered, 15 cards before and after, top 3 match the caption |

Old PNG folders are in `review-reposter/backups/list_cards_pre_omdbfix_20261226/`.

### Staged review cards whose media poster was a copy of a wrong film poster, fixed (3)

`backfill_letterboxd.py` copied site posters into `review-reposter/media/`, so three staged review cards carried the wrong film.

| Queue id | Old media poster | Result |
|---|---|---|
| `lbaliveinjoburg2005` | District 9 poster | Media replaced with the Letterboxd poster, card re-rendered |
| `lbcurve2016` | Curve, the 2015 feature | Media replaced with the Letterboxd poster, card re-rendered |
| `lbblackmirroreulogy2025` | Black Mirror: Plaything | Media replaced with the Letterboxd poster, card re-rendered |

Old media, PNG and queue files are in `review-reposter/backups/media_wrong_film_20261226/`.

### Already posted list carousels that likely showed a wrong film slide (26)

Nothing was done to these. The list is rebuilt from the current list order, not from the frozen PNGs, so read it as likely, not certain.

| Queue id | Wrong film slide |
|---|---|
| `list-andy-serkis-ranked-motion-capture-soul-damage` | Star Wars: The Force Awakens (2015) |
| `list-arwins-tony-scott-ranking-denzel-five-times` | Déjà Vu (2006) |
| `list-daddy-shark-his-murder-friends` | Primate (2025) |
| `list-denzel-washington-ranked` | Déjà Vu (2006) |
| `list-domhnall-gleeson-ranked` | Star Wars: The Force Awakens (2015) |
| `list-every-trip-i-made-to-imax` | Star Wars: The Force Awakens (2015) |
| `list-found-footage-ranked-sir-put-the-camera-down` | Alive in Joburg (2005) |
| `list-harrison-ford-ranked-grumpy-legend-mileage` | Star Wars: The Force Awakens (2015) |
| `list-horror-ranked-i-paid-to-be-stressed` | Curve (2016) |
| `list-k-cinema-ranked-tears-revenge-and-beautiful` | The Flu (2013) |
| `list-micro-budget-ranked-nolan-made-one-for-six` | Curve (2016), Insidious (2010) |
| `list-one-location-ranked-one-room-one-light-more` | Curve (2016) |
| `list-oscar-isaac-ranked-space-pain-and-sad-eyes` | Star Wars: The Force Awakens (2015) |
| `list-patrick-wilson-ranked-v2` | Insidious (2010) |
| `list-patrick-wilson-ranked` | Insidious (2010) |
| `list-ranked-2003` | Sanib (2003) |
| `list-ranked-2005` | Alive in Joburg (2005) |
| `list-ranked-2006` | Déjà Vu (2006) |
| `list-ranked-2015` | Star Wars: The Force Awakens (2015) |
| `list-ranked-2016` | Curve (2016) |
| `list-samuel-l-jackson-ranked-motherfury-and-mayhem` | Star Wars: The Clone Wars (2008) |
| `list-samuel-l-jackson-ranked` | Star Wars: The Clone Wars (2008) |
| `list-shes-the-main-character` | Star Wars: The Force Awakens (2015) |
| `list-still-shooting-on-film` | Star Wars: The Force Awakens (2015) |
| `list-trip-to-the-cinema-2026` | Primate (2025) |
| `list-two-actors-ranked-nobody-else-was-invited` | Curve (2016) |

## How to put the posters back after the site sync resets them

`autosync_local.py` runs `git reset --hard origin/main` every 6 hours. That reverts every uncommitted change to a tracked file, including these 18 posters and their thumbnails. The Letterboxd posters are kept in `state/lb_poster_audit_20261226/new/`. To restore everything in one go:

    /bin/zsh state/omdb_purge_20261226/reapply.sh

The fix only becomes permanent once it is committed and pushed.

## Related find: staged captions that carried the wrong film's director, genre or runtime

The same OMDb title match that picked wrong posters also wrote the wrong director, genre, runtime and hashtags into staged review cards. All 842 staged or held review cards were compared with Letterboxd, by director name and by IMDb id.

Fixed, 21 staged cards. The `Dir.` line, the director and genre hashtags and the card fields were corrected from Letterboxd and each card PNG re-rendered. Nothing was posted. Backups in `review-reposter/backups/queue_lb_credits_fix_20261226_180921/`, `..._182623/` and `..._182729_handlook/`.

| Queue id | Film | Was | Now |
|---|---|---|---|
| `lbinsidious2010` | Insidious (2010) | Dir. Brian Caunter, #short | Dir. James Wan, #horror |
| `lbgoneinsixtyseconds2000` | Gone in Sixty Seconds (2000) | Dir. Max Votolato, #documentary | Dir. Dominic Sena, #thriller |
| `lbiswear2025` | I Swear (2025) | Dir. Kitty McVicar, #comedy | Dir. Kirk Jones, #history |
| `lbtalktome2022` | Talk to Me (2022) | Dir. Julian Guerrieri, Farhan Kamdar, #short | Dir. Michael Philippou, Danny Philippou, #horror |
| `lbtheson2022` | The Son (2022) | Dir. Davuth Chheang, #short | Dir. Florian Zeller, #drama |
| `lbundertone2025` | undertone (2025) | Dir. Shaun Munro, #short | Dir. Ian Tuason, #horror |
| `lb5centimeterspersecond2025` | 5 Centimeters per Second (2025) | Dir. Makoto Shinkai, #animation (the 2007 anime) | Dir. Yoshiyuki Okuyama, #drama |
| `lbchildrenofmen2006` | Children of Men (2006) | genre Talk Show, #talkshow | genre Science Fiction, #scifi |
| `lbschindlerslist1993` | Schindler's List (1993) | genre Documentary, #documentary | genre History, #history |
| `122177329658468756` | Her (2013) | Dir. Ned Benson, 100 min, #drama | Dir. Spike Jonze, 126 min, #sciencefiction |
| `122187241868468756` | Primate (2025) | Dir. Lampros Kordolaimis, 8 min, #animation | Dir. Johannes Roberts, 89 min, #thriller |
| `122208715334468756` | The Last House (2026) | Dir. Sean Cain, 91 min | Dir. Louis Leterrier, 110 min, #sciencefiction |
| `122221660976468756` | Throne of Blood (1957) | Dir. Dan Brazier, #comedy | Dir. Akira Kurosawa, 108 min, #history |
| `122213996318468756` | Life After You (2026) | Dir. Sarah T Schwab twice, 90 min | Dir. Marla Ancheta, 116 min |
| `122212778492468756` | A Friend of Dorothy (2025) | tail said Dir. Andrés García, #short | Dir. Lee Knight, 22 min, #comedy |
| `122213444342468756` | Butterfly (2024) | tail said Dir. Shelley Roxanne, #short | Dir. Florence Miailhe, 15 min, #animation |
| `122207578628468756` | Grave of the Fireflies (1988) | no director, genre Talk Show, #talkshow | card director Isao Takahata, 89 min, #animation |
| `122202019628468756` | Obsession (2025) | no director, genre Drama | card director Curry Barker, 109 min, #thriller |
| `122202023396468756` | The Witch (2015) | no director, no runtime | card director Robert Eggers, 92 min, #mystery |
| `122210752286468756` | Sacrifice (2025) | no director, genre Thriller | card director Romain Gavras, 100 min, #comedy |
| `122211648758468756` | Sacrifice (2025), second card | no director, genre Thriller | card director Romain Gavras, 100 min, #comedy |

Same person under another spelling, left alone (5): Ne Zha (2019) and Ne Zha 2 (2025) Yu Yang is Jiao Zi, Bad Genius (2017) Baz Poonpiriya is Nattawut Poonpiriya, Rewind (2023) Mae Czarina Cruz is Mae Cruz-Alviar, Soulmate (2023) Young-Keun Min is Min Yong-keun.

None of these sat in the next 60 scheduled fires. The checker is `review-reposter/tools/lb_credits_fix.py` (dry run by default).

Already published with the wrong director, nothing done here: Life After You (2026). The Facebook post of September 25 2026 (fbid 122213996318468756) and the posted Instagram card `lblifeafteryou2026` both say Dir. Sarah T Schwab. Letterboxd says Marla Ancheta. Because the harvested Facebook text itself carries that line, the staged card `122213996318468756` will pick it up again at the next `build_all.py` rebuild until the Facebook post is edited.
