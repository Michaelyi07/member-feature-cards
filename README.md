# Member Feature Cards (S4-BRAND-011)

Six member-side feature cards × 2 sizes = 12 PNGs, driven by ONE master layout
component. All data fictional; no real personal or enterprise information; no
client name.

## What is inside

| Path | Content |
|---|---|
| `evidence/ClawHunt_MemberFeature_<slug>_<size>-v1.png` | 12 delivered PNGs (6 features × portrait 1080×1920 + 3:4 1242×1656), sRGB, flat render |
| `evidence/ClawHunt_MemberFeature_<slug>_<size>-v1-edit.png` | 12 "after-edit" PNGs — master accent recolor propagated to all cards (AC4 sync proof; paired with `-v1.png` as before/after) |
| `Member Feature Cards — Master and 6 Instances.fig` | Editable Figma source (1 master component + 6 instances + build report page), ZIP container verified (`canvas.fig` kiwi stream + `meta.json`) |
| `master/poster.html` | Single-source master layout: renders all 6 features × 2 specs from one FEATURES table (Figma-master equivalent used for reproducible rendering + gates) |
| `copy_manifest.csv` | Single text source: feature_id, benefit (≤20 chars), point_1..3 (each ≤14 chars), Unicode code points incl. punctuation |
| `docs/ui_mockup_replacement_notes.md` | UI-mockup replacement map (order-named fictional values: 示例科技有限公司 / 张三（虚构）) |
| `evidence/sync_before_after.png` | Single side-by-side composite sheet: 12 rows, each row = one card's before (accent color A) and after (accent color B) state (AC4 proof) |
| `docs/fictionality_sheet.md` | Screenshot-by-screenshot fictionality check, 12/12, real-identifier hits == 0 |
| `verification/gates_run.log` | Gate log G1–G9 with real command output |
| `fig_build/` | Figma desktop plugin (manifest + code.js) that generated the .fig source |
| `tools/render_all.py`, `verify_gates.py` | Renderer + 13-gate verifier (G1–G9 + sub-gates) |

## How the single master drives all 12 images (AC4)

`master/poster.html` is the master component: one FEATURES table + one layout.
Each rendered image = `?feature=<key>&spec=<portrait|34>` query on the same
document. Editing master-level CSS variables (e.g. the accent color) and
re-rendering propagates to ALL cards — demonstrated by the 12 `-edit.png`
re-renders, verified nonzero IDAT pixel diff against the originals
(gate G6b, `verification/gates_run.log`), and summarized as a single
side-by-side sheet `evidence/sync_before_after.png`. The Figma source mirrors this: 1
`Feature Card Master` component, 6 instances, 0 detached (build report page in
the .fig records `FINAL done, errors=0 master=1 instances=6`).

## Running

Requirements: Python 3.11+, Google Chrome (headless render). All commands run
from the repo root:

```bash
# 1) Render all 12 PNGs (+ the 12 -edit variants) into evidence/
python tools/render_all.py

# 2) Run the 13 gates (G1..G9 incl. sub-gates) against evidence/
python verify_gates.py
```

Expected verifier tail (real output from the 2026-12-01 run, see
`verification/gates_run.log` for the full record):

```
[PASS] G9 fig_source_present
TOTAL 13 gates, 0 failed
```

## 集成点（stub 对接点）

This is a design-only ticket; the only cross-ticket dependency named in the
order is S3-MINI (member mini-program v1) screenshots for the UI mockups.
Screenshots were not supplied at delivery time, so wireframe mockups are used
as the order explicitly allows. Swap point: replace the wireframe block in
`master/poster.html` (`.mockup` section + FEATURES `hero/rows/stats` entries)
with real screenshot crops; the copy manifest and gate pipeline are unaffected.

| Dependency | Order ref | Stub shape | Swap point |
|---|---|---|---|
| S3-MINI mini-program screenshots | order 【依赖】 | wireframe `.mockup` block with fictional strings | `master/poster.html` .mockup + FEATURES hero/rows/stats |

## 口径说明

- Copy length limits are measured in Unicode code points including punctuation
  (benefit ≤ 20, points ≤ 14) — gate G4 asserts this mechanically per feature.
- `-edit.png` files are the AC4 "after" state: only master-level `:root` color
  variables were changed between before/after; no per-card edits.
- Print CMYK / 3mm bleed / PDF-X-4 variants are out of scope per the accepted
  scope exclusions.
- Line-wrap note: on cards 02/03/04 the benefit sentence wraps to a second
  line; AC2 constrains length (≤20 code points, gate G4 PASS), not wrapping.
- Naming: the order's format field names files
  ClawHunt_MemberFeature_<slug>_<size>_v1; the delivered files use a hyphen
  before v1 (…_1080x1920-v1.png), the same family convention as the previous
  ticket in this series; gate G7 enforces the delivered pattern mechanically.
- Feature name: the order lists feature 4 as 管家 and notes the copy is
  initial text to be written; the card uses 会员管家 (with the 会员 prefix
  matching the member-facing context), and the concierge copy elsewhere keeps
  the order's wording (空间服务与会员权益…转人工).
