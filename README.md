# Tree

My family tree, shown at yahya.build/tree. The site (Yahya.Build) includes this repo as a git submodule at `public/tree`.

## family.json

One entry per person. Only `id`, `sex` and `parents` are required.

```json
{ "id": "ali", "ism": "Ali", "shuhra": "Ali ibn Abi Talib", "nasab": "ibn Abi Talib",
  "kunya": ["Abu al-Hasan", "Abu Turab"], "nisba": ["al-Hashimi", "al-Qurashi"], "honorific": "(RA)",
  "ar": { "ism": "علي", "shuhra": "علي بن أبي طالب", "nasab": "بن أبي طالب", "kunya": ["أبو الحسن", "أبو تراب"],
          "nisba": ["الهاشمي", "القرشي"], "honorific": "رضي الله عنه" },
  "frame": "gold", "jump": true, "sex": "M", "parents": [] }
```

Relations
- `id`: a short unique key, used to refer to the person from other entries.
- `parents`: ids of their parents. Children, siblings and couples are worked out from this, so record each link once.
  Half-siblings: give each their own parent pair (Sahar and Suzan share Salwa but each has her own father entry).
- `spouses`: only for a couple with no children recorded.

Name (the parts of a classical Arabic name)
- `ism`: the given name. `null` if not known yet; the card then reads e.g. "Sahar's father".
- `kunya`: list, e.g. `["Abu al-Hasan"]`. The first is used in the full name.
- `laqab`: list of epithets or nicknames. Nicknames are shown in quotes ("Fadl Allah"); epithets with the article
  (al-Zahra) are not. The first is shown on the card and in the nasab of descendants.
- `nisba`: list of attributions to a tribe, place or school, e.g. `["al-Hashimi", "al-Qurashi"]`.
- `laqabFirst: true`: the laqab goes before the name (Shams al-Din Mohammed), not after it (Mohammed "Fadl Allah").
- `prefix`: a title before the name everywhere, including in descendants' nasabs: "Imam" / "الإمام".
- `shuhra`: the name they're best known by, if not the ism. Shown on the card instead of the ism. A person known
  only by a kunya (Abu al-Qasim) can have just a `shuhra`.
- In a nasab each forefather appears with his prefix and all his laqabs (and his kunya if `kunyaInNasab`):
  "ibn Abi al-Qasim Mohammed", "ibn Imam Musa al-Kazim".
- nasab: **not stored**; built from each person's father: "Salwa bint Sharaf ibn Mohammed "Fadl Allah" ibn ...".
  Where the line in the file ends, a stored `nasab` string continues it (Ali: "ibn Abi Talib"). "Abu" becomes
  "Abi" after ibn/bint (أبو → أبي). The chain stops at a placeholder or an unknown name.
- `kunyaInNasab: true`: his kunya is written before his name in descendants' nasabs (ibn Abi al-Qasim Mohammed).
- `parentUncertain: true`: the link to this person's parents is unverified; its line is drawn dashed and the panel says so.
- `nasabLaqabs`: which of a man's laqabs appear in his descendants' nasabs (default: all), e.g. `["Shams al-Din"]`.
- `teachers: [{id | s, what, source}]`: who the person studied with (intellectual lineage). `id` is someone in
  family.json (linked to their card), `s` an outside scholar in `scholars.json`; `what` is what was passed on (a reading
  of the Qur'an, hadith, fiqh, the khirqa or leadership of an order), `source` a `{title, url}` citation. The panel's
  "Teachers & students" section draws them as a graph (teachers and their teachers above, students below), and
  gathers each person's students from everyone else's `teachers`. A scholar may also have `teachers` and a `short` name for the graph.
- `students: [{s, what, source}]`: outside students (in `scholars.json`), for people whose students aren't in the family.
- `places[].kind: "travel"`: a place visited rather than lived in. Homes get numbered gold pins;
  travels get small teal pins and their own "Travels" list in the panel. A place may have a `url`
  (e.g. a Google Maps link); its name in the list then links to it.
- `places[].trip`: a name shared by travels taken as one trip, listed in the order visited. The map chains them
  with arrows from city to city, and the Travels list shows them as one line ("Name: A → B → C").
- `places[].sights`: the key places visited in a trip's city, `[{name, url, note}]`. The city becomes a button in the
  Travels list that opens a little list of them, and the map pin's popup lists them too.
- `masajid`: masajid prayed in, `[{name, lat, lon, region, url}]`, with `masajidSource` linking the Google Maps list
  they came from. They have their own "Masajid" tab: a map of green dots framed on the Bay Area, and the list grouped
  by region (`MASJID_REGIONS` in index.html sets the order).
- `strava`: hikes and runs from Strava, `{profile, updated, activities: [{id, name, type, date, place, mi, ft, secs, route}]}`
  (miles, feet and moving seconds, as Strava gives them), shown as the "Hiking & running" section. Refreshed by
  hand through the Strava connector; treadmill and auto-logged walks are left out. A hike's `route` ([[lat, lon], ...],
  every other point of its Strava GPS stream) is drawn on the map in the Hiking & running tab; runs over 5 miles
  get a `route` too (shorter runs start at home, so they have none). `routeNote` marks a route that isn't the GPS
  track (the Crosstown Trail walk: Strava recorded none, so it's the trail as mapped on OpenStreetMap).
  Hikes recorded on AllTrails go in the same list with `source: "AllTrails"`, `url` (the recording), and `ftEstimated`
  (climb worked out from the GPX elevations, shown with ~); their `id` starts with "at-".
  `miEstimated` marks a distance measured along the mapped trail, not recorded (the Mist Trail hike in Yosemite).
  `type: "OffRoad"` entries (Oceano Dunes) go in an "Off-road" list with no stats; `swirl: true` marks a route drawn for
  fun (loops through the dunes), not a recorded path.
- `parks`: national parks, `{title, list: [{name, url, visited, note}]}`, shown at the top of Hiking & running with
  the National Park Service arrowhead (`img/nps-logo.svg`, public domain, from Wikimedia Commons): in colour once
  `visited` (a date), greyed out until then.
- `hifz`: Qur'an memorization progress, shown as the "Hifz" section: `{ "source", "since", "updated", "surahs": [{ "n",
  "name", "ar", "ayahs", "known": "1-38,259", "count" }], "practice": {...} }`. Made from a Tarteel data
  export with `python3 -I tools/tarteel_hifz.py <export>/data family.json`; only this summary is kept, not the export.
- `dna`: a genetic ancestry estimate shown as bars in the panel: `{ "source", "updated", "groups": [{ "name",
  "pct", "regions": [{ "name", "match": "very close" | "distant", "lat", "lon" }], "lines": ["kenzi" | "kassed" | "qteishat" | "syrian"], "note", "sub": [...] }] }`. `lines`
  tags a population with the grandparent lines it most plausibly comes through (coloured as on the lands map). The
  panel lists only the innermost populations (the larger groups are sums of them), largest first, with those under 1%
  folded away. Regions with lat/lon also glow on the lands map under "Show DNA regions".
  A population may carry an estimated `"split": [{ "lines", "pct", "note" }]` between lines, worked out from relatives'
  reports (Sahar's and Mostafa El-Kassed's); the summary bar then counts each part with its line, marked ~.
- `called`: the name someone is usually called by in the family (Mohamed Gaber), used where a short name could be ambiguous.
- `clan: true`: a clan or branch name rather than a recorded person (the Kenzi clan genealogy above Qaddal). It is drawn
  like a person, but never counts as a father in a nasab.
- `nasabStop: true`: descendants' nasabs end at this forefather (Nasr "Qutaysh", founder of the Qteishat), in the
  full-name line and the panel; the panel's "full lineage" button shows the whole chain.
- `honorific`: after the name, e.g. "(RA)", "ﷺ". `title`: a line under the name, e.g. "Rasul Allah".
- `ar`: the same fields in Arabic script. The Arabic nasab uses بن / بنت and stops at the first forefather
  without an Arabic `ism`.
- The older `name` field is still read, as the ism.

Display
- The panel under the buttons shows the selected person's full name, in the order kunya, ism, laqab, nasab, nisba,
  honorific, in English and Arabic. Hovering a card shows the same.
- `placeholder: true`: a stand-in name (e.g. "Ancestor 12"), greyed out and left out of nasabs; replace it and
  drop the flag once known.
- `frame`: `"gold"` for a gold-bordered card, `"prophet"` for the Prophet's ﷺ card.
- `jump: true`: a button above the tree that jumps to this person (it selects their child in the line, so the view
  shows them with their spouse and both sets of parents).
- `born`, `died`: shown in the panel (the card shows just the years). `bornHijri`, `diedHijri`: the Hijri dates, shown beside them.
- `bio`: a biography, shown in the panel when the card is clicked; leave a blank line between paragraphs.
  `ar.bio` for one in Arabic.
- `sources`: `[{ "title": "al-Zirikli, al-A'lam 4:154", "url": "https://qaf.ai/passages/…" }]`, listed as links under the biography.
- `places`: where and when they lived, in order, drawn on the panel's map as numbered pins joined by a line:
  `[{ "place": "Hebron", "lat": 31.524, "lon": 35.111, "from": "1300", "to": "1340", "note": "taught here" }]`.
  `note` is any short description shown beside the place and in its pin: "born here", "lived here", "studied here",
  "taught here", "died here", "buried here".

Clicking a card opens a panel with the name taken apart (title, kunya, ism, laqab, nasab, nisba, shuhra,
honorific, in English and Arabic), the biography and the map.

## Sources

- `sources/qteish-mushajjar.jpg`: the printed chart *Mushajjar al-Sadah Al Qutaysh al-Fawa'ir fi Lubnan wa Filastin wal-Urdun*,
  prepared by Wa'il ibn Ibrahim ibn Ahmad al-Fa'ouri al-Rifa'i al-Husayni (1433 AH / 2011). Opened by the "Source" button.

## Previewing locally

The page loads its library from `/tree/vendor/`, so serve a folder that has this repo at `tree/`:

```sh
mkdir -p /tmp/tree-preview && ln -sfn ~/Tree /tmp/tree-preview/tree
cd /tmp/tree-preview && python3 -m http.server 8811
# open http://localhost:8811/tree/
```

## Deploying

yahya.build/tree is served from the site repo (`yahya-s9/Yahya.Build`), which includes this repo as the submodule
`public/tree`. Vercel deploys the site on every push to its `main`, so going live takes two pushes: this repo, then
the site's pointer to the new commit. The site is updated from a clean worktree of `origin/main`, so nothing else in
a local checkout of the site (unfinished branches, uncommitted files) goes out with it.

```sh
# 1. Push this repo
cd ~/Tree && git push origin main

# 2. Point the site at the new commit and push its main (this is the production deploy)
cd ~/Yahya.Build && git fetch origin
git worktree add --detach /tmp/yb-deploy origin/main
cd /tmp/yb-deploy
git submodule update --init public/tree
git submodule update --remote public/tree        # moves public/tree to this repo's latest main
git add public/tree && git commit -m "tree: <what changed>"
git push origin HEAD:main
cd ~/Yahya.Build && git worktree remove --force /tmp/yb-deploy

# 3. Check: live in about 30-40 seconds
curl -s https://yahya.build/tree/family.json | head -c 200
```

If the page still looks old after that, the browser has a cached copy: reload it.

## index.html

The interactive view, drawn with family-chart (MIT, github.com/donatso/family-chart).- `altParents: true`: the sources disagree on this person's father, and `parents` lists each candidate (the first is the one the nasab follows). Each gets its own line instead of being drawn as a couple; add `parentUncertain: true` to dash them. Used for Umar, father of Burhan al-Din Ibrahim al-Ja'bari: the Mawsu'a's Shams al-Din Ahmad Sahib al-Hal vs. the classical biographers' Ibrahim ibn Khalil al-Rab'i.

## scholars.json

Outside teachers and students: `{id, name, ar, died, note}`, one per scholar, referred to by `s` in `teachers` and
`students`. Keep each `note` to a line; the person's full story belongs in their own sources.
