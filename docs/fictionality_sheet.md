# Fictionality Sheet — Member Feature Cards (S4-BRAND-011) (12/12 screenshot-by-screenshot)

> AC3: "All company names, personal names, and data in the UI mockups are fictional
> (verified via screenshot-by-screenshot check)."
> Each of the 12 delivered PNGs was individually opened and visually inspected on
> 2026-12-01 (delivery-day check), in addition to the machine gates G5a/G5b/G5c in
> `verification/gates_run.log` (denylist scan of the master source: 0 hits; required
> fictional markers present; 12/12 rendered copy reports OK).
> Denylist machine-checked fragments: `@gmail.com`, `@qq.com`, CN mobile pattern
> `1[3-9]xxxxxxxxx` (verify_gates.py G5a). Fictional markers required present:
> `示例科技`, `张三（虚构）`, `example.invalid` (G5b).

| # | File (evidence/) | Feature / size | Fictional strings visually confirmed | Real-name/email/phone hits | Rendering defects |
|---|---|---|---|---|---|
| 1 | ClawHunt_MemberFeature_profile_1080x1920-v1.png | 01 企业档案 / 1080×1920 | 示例科技有限公司, 张三（虚构）, 会员空间平台, example.invalid, fabricated stats (92%/312/1,208) | 0 | none |
| 2 | ClawHunt_MemberFeature_profile_1242x1656-v1.png | 01 企业档案 / 1242×1656 | same set as #1 | 0 | none |
| 3 | ClawHunt_MemberFeature_matching_1080x1920-v1.png | 02 资源对接 / 1080×1920 | 需求单 RM-2026-1108 (fabricated id), 会员空间平台, example.invalid, fabricated stats (26/78%/4小时) | 0 | none |
| 4 | ClawHunt_MemberFeature_matching_1242x1656-v1.png | 02 资源对接 / 1242×1656 | same set as #3 | 0 | none |
| 5 | ClawHunt_MemberFeature_events_1080x1920-v1.png | 03 活动报名 / 1080×1920 | 12 月会员开放日 / 闭门会·新能源专场 (fictional events), fabricated counts (46/80/9场), example.invalid | 0 | none |
| 6 | ClawHunt_MemberFeature_events_1242x1656-v1.png | 03 活动报名 / 1242×1656 | same set as #5 | 0 | none |
| 7 | ClawHunt_MemberFeature_concierge_1080x1920-v1.png | 04 会员管家 / 1080×1920 | 张三（虚构） (concierge reply), 会员空间平台, example.invalid, fabricated stats (30秒/98%) | 0 | none |
| 8 | ClawHunt_MemberFeature_concierge_1242x1656-v1.png | 04 会员管家 / 1242×1656 | same set as #7 | 0 | none |
| 9 | ClawHunt_MemberFeature_benefits_1080x1920-v1.png | 05 会员权益 / 1080×1920 | fabricated quota data (会议室时长 12h / 接待场地券 2张 / 6项·2项·14次), example.invalid | 0 | none |
| 10 | ClawHunt_MemberFeature_benefits_1242x1656-v1.png | 05 会员权益 / 1242×1656 | same set as #9 | 0 | none |
| 11 | ClawHunt_MemberFeature_updates_1080x1920-v1.png | 06 会员动态 / 1080×1920 | 示例科技有限公司, 某某贸易有限公司 (feed rows), fabricated counts (8条/5家/32条), example.invalid | 0 | none |
| 12 | ClawHunt_MemberFeature_updates_1242x1656-v1.png | 06 会员动态 / 1242×1656 | same set as #11 | 0 | none |

Result: **12/12 PASS — client_name_hits == 0, real_identifier_hits == 0.**

Rendering-appearance notes (cosmetic, within AC constraints, recorded for
completeness): card 03 (events, 1242x1656) row 2 subtitle sits tightly against
its row bounds; card 04 (concierge, 1242x1656) row 2 "7×24" starts very close
to its row edge. No character clipping was observed; copy remains fully legible
on both. All other images: no appearance anomalies noted.

Note on line-wrap: on cards 02/03/04 the benefit sentence wraps to a second line
(Chinese text, ≤20 code points per AC2 — gate G4 PASS). This is a layout style
outcome within the ordered constraints, not a fictionality or copy-length defect.
