# -*- coding: utf-8 -*-
"""
interface-as-world · gate-file completeness check (zero dependencies)

A missing gate file means a step was skipped (SKILL.md, "Gate files"). This
script makes that check mechanical at delivery time instead of trusting the
executor's memory.

Usage:
  python gatecheck.py <project-dir> [--new-design] [--brand]

  --new-design  direction-approved.md becomes required (the three-direction
                gate ran and the choice was recorded)
  --brand       brand-spec.md becomes required (a real brand was involved)

polish-log.md is always required: nothing ships without a polish loop.
Exit code: 0 all gate files present, 1 missing or empty.
"""
import argparse
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def check(project: Path, name: str, why: str):
    f = project / name
    if not f.exists():
        return (name, False, f"missing — {why}")
    if f.read_text(encoding="utf-8", errors="ignore").strip() == "":
        return (name, False, f"empty — {why}")
    return (name, True, "ok")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project", help="project folder holding the gate files")
    ap.add_argument("--new-design", action="store_true",
                    help="require direction-approved.md (three-direction gate ran)")
    ap.add_argument("--brand", action="store_true",
                    help="require brand-spec.md (a real brand was involved)")
    a = ap.parse_args()

    project = Path(a.project)
    if not project.is_dir():
        print(f"[GATE-FAIL] project folder not found: {project}")
        sys.exit(1)

    wanted = [("polish-log.md",
               "the polish loop ran before delivery (SKILL.md step 6)")]
    if a.new_design:
        wanted.append(("direction-approved.md",
                       "the three-direction gate ran and the choice was recorded"))
    if a.brand:
        wanted.append(("brand-spec.md",
                       "brand tokens and assets were recorded"))

    failed = False
    for name, why in wanted:
        name, ok, msg = check(project, name, why)
        print(f"  {name}: {'OK' if ok else '[MISSING] ' + msg}")
        failed |= not ok

    # weak signal, never a gate: did the log actually record rounds?
    log = project / "polish-log.md"
    if log.exists() and "round" not in log.read_text(encoding="utf-8", errors="ignore").lower():
        print("  [warn] polish-log.md mentions no round — one block per round is the contract")

    if failed:
        print("[GATE-FAIL] a missing gate file means a step was skipped — go back, do not deliver")
        sys.exit(1)
    print("[GATE-PASS] gate files present")


if __name__ == "__main__":
    main()
