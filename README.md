# Tree

My family tree, shown at yahya.build/tree. The site (Yahya.Build) includes this repo as a git submodule at `public/tree`.

- `family.json`: the record. One entry per person:
  `{ "id": "sahar", "name": "Sahar", "sex": "F", "parents": ["salwa", "sahar-father"] }`
  - `id`: a short unique key, used to refer to the person from other entries.
  - `parents`: ids of their parents. Children, siblings and couples are worked out from this, so record each link once.
  - `name`: `null` if not known yet; the card then reads e.g. "Sahar's father".
  - `placeholder: true`: a stand-in name (e.g. "Ancestor 12"), shown greyed out; replace the name and drop the flag once known.
  - `frame`: `"gold"` for a gold-bordered card, `"prophet"` for the Prophet's ﷺ card.
  - `jump: true`: adds a button above the tree that jumps to this person (it selects their child in the line, so the view shows them with their spouse and both sets of parents).
  - `honorific` (e.g. "(RA)", "ﷺ", shown after the name), `arabic` (name in Arabic script), `title` (a line under the name).
  - Optional: `laqab` (shown in quotes after the name), `born`, `died`, `spouses` (for a couple with no children recorded).
  - Half-siblings: give each their own parent pair. Sahar and Suzan share their mother but each has their own father entry.
- `index.html`: the interactive view, drawn with family-chart (MIT, github.com/donatso/family-chart).
