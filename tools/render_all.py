"""Render 12 member-feature-card PNGs via headless Chrome + geometry reports.

All outputs are real runs against master/poster.html (the Figma master
equivalent). 6 features x 2 specs = 12 PNGs; sRGB enforced.
"""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHROME = os.environ.get("CHROME", "C:/Program Files/Google/Chrome/Application/chrome.exe")
MASTER = ROOT / "master" / "poster.html"
EV = ROOT / "evidence"

FEATURES = ("profile", "matching", "events", "concierge", "benefits", "updates")
SPECS = {"portrait": (1080, 1920), "34": (1242, 1656)}
SLUG = {"profile": "profile", "matching": "matching", "events": "events",
        "concierge": "concierge", "benefits": "benefits", "updates": "updates"}


def render(feature: str, spec: str, edit: bool = False, dump: bool = False) -> str:
    w, h = SPECS[spec]
    params = f"feature={feature}&spec={spec}"
    if edit:
        params += "&master=edit"
    url = f"file:///{MASTER.as_posix()}?{params}"
    cmd = [
        CHROME, "--headless", "--disable-gpu", "--hide-scrollbars",
        "--force-device-scale-factor=1", "--force-color-profile=srgb",
        f"--window-size={w},{h}", "--virtual-time-budget=6000",
    ]
    if not dump:
        out = EV / f"ClawHunt_MemberFeature_{SLUG[feature]}_{w}x{h}-v1{'-edit' if edit else ''}.png"
        cmd.append(f"--screenshot={out}")
    if dump:
        cmd.append("--dump-dom")
    cmd.append(url)
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    return r.stdout


def parse_report(dom: str) -> dict:
    marker = '<pre id="geo-report" style="display:none;">'
    i = dom.find(marker)
    if i < 0:
        raise RuntimeError("geo-report missing (page script did not run)")
    j = dom.find("</pre>", i)
    return json.loads(dom[i + len(marker):j])


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    EV.mkdir(exist_ok=True)
    reports: dict[str, dict] = {}
    fails: list[str] = []

    print("== render 6 features x 2 specs ==")
    for feature in FEATURES:
        for spec, (w, h) in SPECS.items():
            render(feature, spec, edit=False, dump=False)
            dom = render(feature, spec, edit=False, dump=True)
            rep = parse_report(dom)
            png = EV / f"ClawHunt_MemberFeature_{SLUG[feature]}_{w}x{h}-v1.png"
            rep["png"] = png.name
            rep["sha256"] = hashlib.sha256(png.read_bytes()).hexdigest() if png.exists() else None
            reports[f"{feature}_{spec}"] = rep
            ok = rep["benefit_ok"] and rep["points_ok"]
            if not ok:
                fails.append(f"{feature}_{spec}")
            print(
                f"{'PASS' if ok else 'FAIL'} {feature:<10} {spec:<8} "
                f"benefit={rep['benefit_len']}/20 points={rep['point_lens']}/14 png={png.name}"
            )

    print("== master-edit sync demo (6 features x 2 specs) ==")
    for feature in FEATURES:
        for spec, (w, h) in SPECS.items():
            render(feature, spec, edit=True, dump=False)
            dom = render(feature, spec, edit=True, dump=True)
            rep = parse_report(dom)
            rep["png"] = f"ClawHunt_MemberFeature_{SLUG[feature]}_{w}x{h}-v1-edit.png"
            reports[f"{feature}_{spec}_edit"] = rep
            print(f"edit  {feature:<10} {spec:<8} bg={rep['master_edit']} benefit={rep['benefit_len']}/20")

    (EV / "geo_reports.json").write_text(
        json.dumps(reports, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"TOTAL {len(reports)} renders, {len(fails)} failed: {fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
