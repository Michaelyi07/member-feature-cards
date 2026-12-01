# UI Mockup Replacement Notes — Member Feature Cards (S4-BRAND-011)

> Order context: "界面示意使用核心团队提供的小程序截图；未提供时用线框示意，界面中的企业名、
> 人名与数据全部替换为虚构内容（如「示例科技有限公司」「张三（虚构）」）。"
> S3-MINI mini-program screenshots were **not supplied** at delivery time, so per the order the
> UI area of every card is an original **wireframe mockup** built directly with fictional
> strings (no real screenshot text was ever present, therefore nothing real needed masking).
> This file maps every UI string that could identify a company/person to its fictional value.

## 1. String-level replacement map (source of truth: `master/poster.html` FEATURES table)

| UI slot | Where it appears | Fictional value used | Order-reference example |
|---|---|---|---|
| Company name (card 01 hero + row, card 06 feed row) | UI mockup text layers | `示例科技有限公司` | ✅ exact example given in the order |
| Company name variant (card 06 feed row 2) | UI mockup text layers | `某某贸易有限公司` | derived from the order's example pattern |
| Person name (card 01 contact row, card 04 concierge reply) | UI mockup text layers | `张三（虚构）` | ✅ exact example given in the order |
| Demand-ticket id (card 02 hero) | UI mockup text layers | `需求单 RM-2026-1108` | fabricated id, format-only |
| Brand placeholder (all 6 cards: brand-tag, mockup title bar, QR label) | UI chrome text layers | `会员空间平台` | the order's designated placeholder brand text |
| QR target (all 6 cards, bottom-right label) | QR placeholder label | `example.invalid` | RFC 2606 reserved TLD, unresolvable by design |
| All metrics/percentages/counts (stats rows on all 6 cards) | UI mockup stat layers | e.g. `92%`, `312`, `1,208`, `46/80`, `剩余 12 小时` | fabricated volumes, no real business data |

## 2. Data fabrication boundary

- No real enterprise name, person name, phone, email, ticket id or business metric appears in
  any of the 12 PNGs, the Figma source, or the HTML master. Machine check: gate **G5a**
  (denylist scan of master source, 0 hits) and **G5b** (required fictional markers present) in
  `verification/gates_run.log`.
- Names follow the two examples the order itself supplies (`示例科技有限公司`, `张三（虚构）`);
  the card-06 second row uses `某某贸易有限公司`, whose 某某 ("so-and-so") marker is an
  explicit fictional placeholder in Chinese business writing, so no real brand is
  approached.
- QR placeholder points at `example.invalid`, which cannot resolve or route anywhere.

## 3. Why wireframes instead of screenshots

The order allows this explicitly ("未提供时用线框示意"). Consequence for acceptance: there is
no real-screenshot layer in these deliverables; the fictionality check is therefore a
text-layer scan of all rendered strings (G5a/G5b/G5c) plus a per-image visual inspection
recorded in `fictionality_sheet.md`.
