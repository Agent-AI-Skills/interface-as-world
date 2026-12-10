# -*- coding: utf-8 -*-
"""
interface-as-world · appearance ledger & taste memory (zero dependencies)

Usage:
  python ledger.py add <deliverable.html-or-dir> --project <name> [--note "source: designer/work/style"]
  python ledger.py preference "verbatim taste quote" --scope "xiaohongshu graphics only"
  python ledger.py list                                # recent look families and lessons
  python ledger.py check <file.html...>                # clash check against recent deliveries

Data: ~/.interface-as-world/ledger.json (local machine only, never uploaded)
Use: run `ledger.py list` before starting — actively avoid recent look families;
run `add` after delivery so the next project knows what to avoid.
"""
import argparse, json, re, sys
from datetime import date
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HOME = Path.home() / ".interface-as-world"
DB = HOME / "ledger.json"

# Look-family signatures: coarse clusters, enough to catch "three drafts in one family"
# and "clash with the last project"
FAMILIES = [
    ("warm-paper-serif", r"#F[0-4][0-9F]{2}(E|F)[0-9A-F]|serif|Song|Noto Serif"),
    ("dark-single-accent", r"#0[B0-9A-F]{2}|#111|#0d1b|dark|acid"),
    ("newspaper", r"column|newspaper|thin rules"),
    ("saas-cards", r"border-radius:\s*\d+px.*shadow|card"),
    ("purple-gradient", r"gradient.*#[89ab]|purple"),
]


def load():
    if DB.exists():
        try:
            return json.loads(DB.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            pass
    return {"deliveries": [], "preferences": []}


def save(db):
    HOME.mkdir(parents=True, exist_ok=True)
    DB.write_text(json.dumps(db, ensure_ascii=False, indent=1), encoding="utf-8")


def sniff_family(html_text):
    hits = []
    low = html_text.lower()
    for name, pat in FAMILIES:
        if re.search(pat, low, re.I):
            hits.append(name)
    return hits or ["unclassified"]


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)

    a_add = sub.add_parser("add")
    a_add.add_argument("path")
    a_add.add_argument("--project", required=True)
    a_add.add_argument("--note", default="")

    a_pref = sub.add_parser("preference")
    a_pref.add_argument("quote")
    a_pref.add_argument("--scope", default="general")

    a_list = sub.add_parser("list")
    a_list.add_argument("--limit", type=int, default=8)

    a_check = sub.add_parser("check")
    a_check.add_argument("paths", nargs="+")

    a = ap.parse_args()
    db = load()

    if a.cmd == "add":
        p = Path(a.path)
        texts = []
        if p.is_dir():
            texts = [f.read_text(encoding="utf-8", errors="ignore") for f in p.glob("*.html")]
        elif p.exists():
            texts = [p.read_text(encoding="utf-8", errors="ignore")]
        fams = sorted({fam for t in texts for fam in sniff_family(t)}) or ["unclassified"]
        db["deliveries"].append({"date": str(date.today()), "project": a.project,
                                 "families": fams, "note": a.note,
                                 "source": str(p.resolve())})
        save(db)
        print(f"recorded: {a.project} -> family {fams}" + (f" ({a.note})" if a.note else ""))
        recent = [d for d in db["deliveries"][-6:-1] if set(d["families"]) & set(fams)]
        for d in recent:
            print(f"[hint] clashes with recent project '{d['project']}' ({d['date']}): "
                  f"{sorted(set(d['families']) & set(fams))} — change the skeleton, not the colors")

    elif a.cmd == "preference":
        db["preferences"].append({"date": str(date.today()),
                                  "quote": a.quote, "scope": a.scope})
        save(db)
        print(f"taste recorded (local machine only, {DB}): \"{a.quote}\" | scope: {a.scope}")

    elif a.cmd == "list":
        print("== recent deliveries (read before starting; actively avoid) ==")
        for d in db["deliveries"][-a.limit:]:
            print(f"  {d['date']}  {d['project']}  {d['families']}"
                  + (f"  {d['note']}" if d.get("note") else ""))
        print("== taste preferences (scoped; do not let them leak) ==")
        for pf in db["preferences"][-a.limit:]:
            print(f"  {pf['date']}  \"{pf['quote']}\"  [{pf['scope']}]")

    elif a.cmd == "check":
        recent_fams = [fam for d in db["deliveries"][-3:] for fam in d["families"]]
        for path in a.paths:
            p = Path(path)
            t = p.read_text(encoding="utf-8", errors="ignore") if p.exists() else ""
            clash = set(sniff_family(t)) & set(recent_fams)
            print(f"{p.name}: {'[CLASH] ' + str(sorted(clash)) if clash else 'OK'}")


if __name__ == "__main__":
    main()
