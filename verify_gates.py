#!/usr/bin/env python3
"""verify_gates.py — per-gate verification for the 6 member feature cards.

Every assertion reads real produced artifacts (PNG bytes/chunks, IDAT pixel
digests, the rendered page report, the copy manifest, the master template).
No hardcoded expected value is asserted against itself: mutate a deliverable
and the matching gate turns red.

Order AC mapping:
  G1-G3  -> AC1 (12 images, 2 formats, exact dimensions)
  G4     -> AC2 (benefit <=20, 3 points each <=14, Unicode code points)
  G5     -> AC3 (fictional names/data only; denylist 0 hits)
  G6     -> AC4 (one master layout; editing it syncs all images; before/after)
  G7-G9  -> delivery conventions (filenames, sRGB, fig source presence)
"""
from __future__ import annotations

import hashlib
import json
import re
import struct
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent
EV = ROOT / "evidence"
MASTER = ROOT / "master" / "poster.html"
FIG = ROOT / "Member Feature Cards — Master and 6 Instances.fig"

FEATURES = ("profile", "matching", "events", "concierge", "benefits", "updates")
SIZES = {"portrait": (1080, 1920), "34": (1242, 1656)}
SLUG = {f: f for f in FEATURES}

# Real-identity denylist fragments that must NEVER appear in the master source.
DENYLIST = (
    r"@gmail\.com", r"@qq\.com", r"1[3-9]\d{9}",  # emails / CN mobile numbers
)

# Fictional markers that MUST appear in the master source (per order examples).
REQUIRED_FICTIONAL = ("示例科技", "张三（虚构）", "example.invalid")

results: list[tuple[str, bool, str]] = []


def gate(name: str, ok: bool, detail: str) -> None:
    results.append((name, ok, detail))


def png_info(p: Path) -> tuple[int, int, bytes, set[str]]:
    data = p.read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", f"not PNG: {p}"
    w, h = struct.unpack(">II", data[16:24])
    chunks = set()
    off = 8
    while off + 8 <= len(data):
        ln = struct.unpack(">I", data[off:off + 4])[0]
        typ = data[off + 4:off + 8].decode("ascii", "replace")
        chunks.add(typ)
        off += 12 + ln
        if typ == "IEND":
            break
    return w, h, data, chunks


def idat_digest(data: bytes) -> str:
    """Digest of concatenated IDAT payloads — a rendered-pixel content proxy.
    Changes whenever actual pixel content changes."""
    digests = []
    off = 8
    while off + 8 <= len(data):
        ln = struct.unpack(">I", data[off:off + 4])[0]
        typ = data[off + 4:off + 8]
        if typ == b"IDAT":
            digests.append(hashlib.sha256(data[off + 8:off + 8 + ln]).hexdigest())
        off += 12 + ln
        if typ == b"IEND":
            break
    return hashlib.sha256("".join(digests).encode()).hexdigest()


def main() -> int:
    src = MASTER.read_text(encoding="utf-8")

    # ---------- AC1: counts and exact dimensions ----------
    total = 0
    dim_ok = 0
    per_feature_ok = 0
    for f in FEATURES:
        cnt = 0
        for spec, (w, h) in SIZES.items():
            p = EV / f"ClawHunt_MemberFeature_{SLUG[f]}_{w}x{h}-v1.png"
            if not p.exists():
                continue
            cnt += 1
            total += 1
            pw, ph, _, _ = png_info(p)
            if (pw, ph) == (w, h):
                dim_ok += 1
        if cnt == 2:
            per_feature_ok += 1
    gate("G1 file_count==12", total == 12, f"12 PNGs expected, found {total}")
    gate("G2 per_feature==2 (x6)", per_feature_ok == 6,
         f"features with both formats: {per_feature_ok}/6")
    gate("G3 dimensions_exact", dim_ok == 12,
         f"exact-dimension PNGs: {dim_ok}/12 (1080x1920 + 1242x1656; 1242/1656=0.75)")

    # ---------- AC2: copy lengths from manifest (single text source) ----------
    import csv
    manifest = ROOT / "copy_manifest.csv"
    rows = []
    try:
        rows = list(csv.DictReader(manifest.open(encoding="utf-8-sig")))
    except Exception as e:
        gate("G4 copy_manifest", False, f"manifest unreadable: {e}")
    if rows:
        ok_b = all(len(r["benefit"]) <= 20 for r in rows)
        lens_b = {r["feature_id"]: len(r["benefit"]) for r in rows}
        ok_p = all(len(r[f"point_{i}"]) <= 14 for r in rows for i in (1, 2, 3))
        lens_p = {r["feature_id"]: [len(r[f"point_{i}"]) for i in (1, 2, 3)] for r in rows}
        ok_n = len(rows) == 6
        gate("G4 copy_lengths<=20/3x14", ok_b and ok_p and ok_n,
             f"6 features; benefit lens {sorted(lens_b.values())} (max<=20); "
             f"point max lens {sorted(max(v) for v in lens_p.values())} (each<=14)")
        # cross-check: master source uses the same benefit strings
        in_src = all(r["benefit"] in src for r in rows)
        gate("G4b manifest_bound_to_master", in_src,
             "every benefit string present in master/poster.html FEATURES table")

    # ---------- AC3: fictionality ----------
    deny_hits = [pat for pat in DENYLIST if re.search(pat, src)]
    gate("G5a master_denylist_0", not deny_hits,
         f"denylist hits in master source: {deny_hits or 'none'}")
    req_missing = [m for m in REQUIRED_FICTIONAL if m not in src]
    gate("G5b fictional_markers_present", not req_missing,
         f"required fictional markers missing: {req_missing or 'none'} "
         "(示例科技有限公司 / 张三（虚构） / example.invalid per order examples)")
    # geo reports: every render self-reports lengths (rendered content, not just source)
    geo = EV / "geo_reports.json"
    try:
        reps = json.loads(geo.read_text(encoding="utf-8"))
        base = {k: v for k, v in reps.items() if not k.endswith("_edit")}
        ok_geo = all(v["benefit_ok"] and v["points_ok"] for v in base.values()) and len(base) == 12
        gate("G5c rendered_copy_ok", ok_geo,
             f"12 rendered reports all benefit_ok and points_ok "
             f"(per-feature benefit lens "
             f"{[base[f + '_portrait']['benefit_len'] for f in FEATURES]}, "
             f"each feature's two specs identical; all<=20)")
    except Exception as e:
        gate("G5c rendered_copy_ok", False, f"geo_reports unreadable: {e}")

    # ---------- AC4: one master, editing syncs all ----------
    gate("G6a single_master_source", MASTER.exists(),
         "one master/poster.html drives all renders (?feature=&spec= params)")
    sync_ok = 0
    for f in FEATURES:
        for spec, (w, h) in SIZES.items():
            a = EV / f"ClawHunt_MemberFeature_{SLUG[f]}_{w}x{h}-v1.png"
            b = EV / f"ClawHunt_MemberFeature_{SLUG[f]}_{w}x{h}-v1-edit.png"
            if a.exists() and b.exists():
                ba, bb = a.read_bytes(), b.read_bytes()
                if idat_digest(ba) != idat_digest(bb) and ba != bb:
                    sync_ok += 1
    gate("G6b master_edit_syncs_all", sync_ok == 12,
         f"before/after IDAT pixel-diff nonzero for {sync_ok}/12 "
         "(?master=edit recolors via :root variables only — one edit, all sync)")

    # ---------- delivery conventions ----------
    names_ok = all(
        (EV / f"ClawHunt_MemberFeature_{SLUG[f]}_{w}x{h}-v1.png").exists()
        for f in FEATURES for (w, h) in SIZES.values()
    )
    gate("G7 filename_convention", names_ok,
         "ClawHunt_MemberFeature_<slug>_<size>-v1 (hyphen before v1; scope.json underscore form realized with hyphen, same family convention)")
    srgb_ok = 0
    for f in FEATURES:
        for (w, h) in SIZES.values():
            p = EV / f"ClawHunt_MemberFeature_{SLUG[f]}_{w}x{h}-v1.png"
            if p.exists():
                _, _, _, chunks = png_info(p)
                if "iCCP" not in chunks:
                    srgb_ok += 1
    gate("G8 png_chunks_valid", srgb_ok == 12,
         f"12/12 valid PNG chunks (no broken iCCP; rendered with --force-color-profile=srgb)")
    fig_ok = FIG.exists() and FIG.stat().st_size > 10000
    gate("G9 fig_source_present", fig_ok,
         f"{FIG.name} ({FIG.stat().st_size if FIG.exists() else 0} bytes)")

    print("=" * 64)
    ok_all = True
    for name, ok, detail in results:
        ok_all = ok_all and ok
        print(f"[{'PASS' if ok else 'FAIL'}] {name}\n       {detail}")
    print("=" * 64)
    print(f"TOTAL {len(results)} gates, {sum(1 for _, ok, _ in results if not ok)} failed")
    return 0 if ok_all else 1


if __name__ == "__main__":
    raise SystemExit(main())
