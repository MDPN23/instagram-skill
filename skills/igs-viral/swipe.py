#!/usr/bin/env python3
"""
swipe.py - mengurutkan Reels hasil riset manual berdasarkan kelipatan outlier
terhadap median akun masing-masing, menamai formula hook-nya, dan menulis
swipe file Markdown.

Jumlah views mentah bukan bukti. Akun 2 juta follower dengan 400 ribu views
itu hari biasa. Akun 4 ribu follower dengan 400 ribu views menemukan pola yang
layak dipelajari.

Input adalah file tab-separated (TSV) yang kamu kumpulkan secara manual:

    account     followers   median   views    hook
    @contoh     48000       11000    412000   Jarang ada yang bilang kalau 30 Reels pertamamu wajar sepi

Penggunaan:
  python3 swipe.py captured.tsv
  python3 swipe.py captured.tsv --out ~/.claude/instagram-id/swipe.md
  python3 swipe.py captured.tsv --json
"""

import argparse
import json
import os
import re
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HOOKS = os.path.join(HERE, "..", "igs-reel", "hooks.json")
WORD_RE = re.compile(r"[A-Za-z0-9$%'’-]+")

try:
    sys.path.insert(0, os.path.join(HERE, "..", "igs-reel"))
    from hookscore import run as score_hook  # noqa: E402
except Exception:
    score_hook = None


def load_formulas(path):
    try:
        d = json.load(open(path, encoding="utf-8"))
    except Exception:
        return None
    by_id = {h["id"]: h for h in d["hooks"]}
    order = d.get("classify_order") or sorted(by_id)
    return [
        (by_id[i]["id"], by_id[i]["name"], re.compile(by_id[i]["match"], re.IGNORECASE))
        for i in order
        if i in by_id
    ]


def classify(hook, formulas):
    if not formulas:
        return None, "belum-terklasifikasi"
    for fid, name, pattern in formulas:
        if pattern.search(hook):
            return fid, name
    return None, "belum-terklasifikasi"


def read_rows(path):
    raw = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
    lines = [l for l in raw.splitlines() if l.strip() and not l.lstrip().startswith("#")]
    if not lines:
        return []
    head = [c.strip().lower() for c in lines[0].split("\t")]
    if "views" in head and "hook" in head:
        cols, body = head, lines[1:]
    else:
        cols, body = ["account", "followers", "views", "hook"], lines
    rows = []
    for line in body:
        cells = line.split("\t")
        if len(cells) < len(cols):
            cells += [""] * (len(cols) - len(cells))
        r = dict(zip(cols, [c.strip() for c in cells]))
        try:
            r["views"] = int(re.sub(r"[^\d]", "", r.get("views", "")) or 0)
        except ValueError:
            continue
        for k in ("followers", "median"):
            digits = re.sub(r"[^\d]", "", r.get(k, "") or "")
            r[k] = int(digits) if digits else None
        if r["views"] and r.get("hook"):
            rows.append(r)
    return rows


def analyse(rows, formulas):
    used_median = any(r.get("median") for r in rows)
    for r in rows:
        base = r.get("median") or r.get("followers") or 0
        r["baseline"] = base
        r["outlier"] = round(r["views"] / base, 2) if base else None
        r["formula_id"], r["formula"] = classify(r["hook"], formulas)
        r["words"] = len(WORD_RE.findall(r["hook"]))
        if score_hook:
            _, overall, verdict, _ = score_hook(r["hook"])
            r["hook_score"], r["hook_verdict"] = round(overall, 1), verdict
        else:
            r["hook_score"], r["hook_verdict"] = None, None
    ranked = sorted(rows, key=lambda r: -(r["outlier"] or 0))
    third = max(1, len(ranked) // 3)
    top, bottom = ranked[:third], ranked[-third:]

    def med(items, key):
        vals = [i[key] for i in items if i.get(key) is not None]
        return round(statistics.median(vals), 1) if vals else None

    counts = {}
    for r in top:
        counts[r["formula"]] = counts.get(r["formula"], 0) + 1
    return {
        "baseline": "median akun" if used_median else "jumlah follower",
        "n": len(ranked),
        "accounts": len({r.get("account", "") for r in ranked}),
        "reels": ranked,
        "top_formulas": sorted(counts.items(), key=lambda kv: -kv[1]),
        "top_hook_score": med(top, "hook_score"),
        "bottom_hook_score": med(bottom, "hook_score"),
        "top_words": med(top, "words"),
        "bottom_words": med(bottom, "words"),
        "unclassified": sum(1 for r in ranked if r["formula"] == "belum-terklasifikasi"),
    }


def render(a, out=sys.stdout):
    head = (
        f"SWIPE FILE  ·  {a['n']} reels  ·  {a['accounts']} akun  ·  "
        f"baseline: {a['baseline']}"
    )
    print("\n" + head, file=out)
    print("=" * max(len(head), 78), file=out)
    for r in a["reels"]:
        mult = f"{r['outlier']:.1f}x" if r["outlier"] else "   ?"
        score = f"{r['hook_score']:.0f}" if r["hook_score"] is not None else " -"
        fid = f"#{r['formula_id']:<2}" if r["formula_id"] else "-  "
        print(
            f"  {mult:>7}  hook {score:>3}  {fid} {r['formula'][:24]:<24} "
            f"{r.get('account', '')[:16]:<16} {r['views']:>9,}",
            file=out,
        )
        print(f'           "{r["hook"][:96]}"', file=out)
    print("-" * max(len(head), 78), file=out)
    print("POLA YANG BEKERJA DI BATCH INI", file=out)
    if a["top_formulas"]:
        print(
            "  sepertiga teratas:     "
            + ", ".join(f"{n} x{c}" for n, c in a["top_formulas"][:4]),
            file=out,
        )
    if a["top_hook_score"] is not None:
        print(
            f"  median skor hook:      atas {a['top_hook_score']:.0f}  "
            f"vs bawah {a['bottom_hook_score']:.0f}",
            file=out,
        )
    print(
        f"  median panjang hook:   atas {a['top_words']} kata  "
        f"vs bawah {a['bottom_words']} kata",
        file=out,
    )
    print(
        f"  belum terklasifikasi:  {a['unclassified']} dari {a['n']}. Baca manual, "
        "biasanya di situ ada pola baru yang belum masuk hooks.json.",
        file=out,
    )
    print(
        "\n  Catatan: 12 reels belum cukup jadi kesimpulan; kumpulkan minimal 30-40 reels\n"
        "  dari 6+ akun sebelum menjadikannya patokan strategi.\n",
        file=out,
    )


def to_markdown(a):
    lines = [
        "# Swipe File Instagram Indonesia",
        "",
        f"{a['n']} reels dari {a['accounts']} akun. Diurutkan berdasarkan kelipatan atas {a['baseline']}.",
        "",
    ]
    for r in a["reels"]:
        mult = f"{r['outlier']:.1f}x" if r["outlier"] else "?"
        lines += [
            f"## {mult}  {r['formula']}  ({r.get('account', '')})",
            f"- views: {r['views']:,}  baseline: {r['baseline']:,}",
            f"- skor hook: {r['hook_score']}  panjang: {r['words']} kata",
            f'- hook: "{r["hook"]}"',
            "",
        ]
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description="Urutkan reels hasil riset berdasarkan kelipatan outlier.")
    ap.add_argument("input", nargs="?", default="-", help="file TSV, atau - untuk stdin")
    ap.add_argument("--hooks", default=HOOKS, help="path ke igs-reel/hooks.json")
    ap.add_argument("--out", help="tulis swipe file dalam format Markdown ke path ini")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    rows = read_rows(args.input)
    if not rows:
        print("tidak ada baris valid. Butuh file TSV dengan minimal kolom views dan hook.", file=sys.stderr)
        sys.exit(2)
    formulas = load_formulas(args.hooks)
    a = analyse(rows, formulas)
    if not formulas:
        print("catatan: hooks.json tidak ditemukan, formula tidak dinamai. Pakai --hooks.", file=sys.stderr)
    if score_hook is None:
        print("catatan: hookscore.py tidak dapat diimpor, skor hook dilewati.", file=sys.stderr)

    if args.json:
        print(json.dumps(a, indent=2, ensure_ascii=False))
    else:
        render(a)
    if args.out:
        path = os.path.expanduser(args.out)
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        open(path, "w", encoding="utf-8").write(to_markdown(a))
        print(f"tersimpan di {path}", file=sys.stderr)


if __name__ == "__main__":
    main()
