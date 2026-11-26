#!/usr/bin/env python3
"""
beats.py - mengubah skrip Reel Bahasa Indonesia menjadi beat sheet berwaktu
sebelum kamu mulai syuting.

Memperkirakan durasi ucap tiap baris, menyusunnya ke timecode, dan menandai
empat hal yang paling sering bikin penonton kabur:
1. Hook lebih dari 3 detik.
2. Satu beat kepanjangan (> 4 detik tanpa ganti visual/frame).
3. Tiga beat beruntun tanpa hal konkret (angka, nama, nominal).
4. Tidak ada loop balik ke kata kunci di hook.

Default kecepatan bicara Bahasa Indonesia: 145 WPM (karena rata-rata suku kata
per kata lebih panjang daripada Bahasa Inggris). Ubah dengan --wpm sesuai
kecepatan bicaramu di voice.md.

Penggunaan:
  python3 beats.py script.txt
  python3 beats.py script.txt --target 30
  python3 beats.py script.txt --wpm 160 --target 45
  pbpaste | python3 beats.py -
  python3 beats.py script.txt --json
"""

import argparse
import json
import re
import sys

WORD_RE = re.compile(r"[A-Za-z0-9$%'’-]+")
SENT_RE = re.compile(r"[^.!?]+[.!?]*")
CONCRETE_RE = re.compile(
    r"(?:[Rr][Pp]\.?\s?\d|\$\s?\d|\b\d[\d.,]*\b|(?<!^)\b[A-Z][a-z]{2,}\b)",
    re.MULTILINE,
)
STOPWORDS = {
    "yang", "yg", "dan", "atau", "tapi", "tetapi", "kalau", "kalo", "jika",
    "di", "ke", "dari", "untuk", "buat", "dengan", "sama", "pada", "dalam",
    "itu", "ini", "adalah", "jadi", "karena", "gara", "agar", "supaya",
    "kamu", "lo", "lu", "anda", "kalian", "aku", "gue", "gw", "saya",
    "kita", "kami", "mereka", "dia", "nya", "tidak", "nggak", "gak", "ga",
    "bukan", "jangan", "bisa", "akan", "sudah", "udah", "belum", "masih",
    "juga", "aja", "saja", "cuma", "hanya", "banget", "sangat", "lebih",
    "paling", "ada", "satu", "semua", "tiap", "setiap", "pas", "saat",
    "nah", "sih", "deh", "dong", "kok", "kan", "ya", "nih", "tuh",
}

HOOK_WINDOW = 3.0   # detik. Lewat dari ini, jempol sudah memutuskan.
MAX_BEAT = 4.0      # detik maksimal pada satu ide tanpa perubahan visual.
ABSTRACT_RUN = 3    # beat beruntun tanpa angka/nama/hal konkret.


def words(text):
    cleaned = re.sub(r"(?<=\d)[.,](?=\d)", "", text)
    cleaned = re.sub(r"\bRp\.?\s+(?=\d)", "Rp", cleaned, flags=re.IGNORECASE)
    return WORD_RE.findall(cleaned)


def pretty(token):
    return re.sub(r"(\d)(?=(\d{3})+$)", r"\1.", token)


def tc(seconds):
    m, s = divmod(seconds, 60)
    return f"{int(m)}:{s:04.1f}"


def split_beats(raw, wps):
    """Satu baris adalah satu beat, kecuali terlalu panjang untuk satu tarikan."""
    beats = []
    for line in [l.strip() for l in raw.splitlines()]:
        if not line:
            continue
        if len(words(line)) / wps <= MAX_BEAT * 1.5:
            beats.append(line)
            continue
        parts = [p.strip() for p in SENT_RE.findall(line) if p.strip()]
        buf = ""
        for part in parts:
            candidate = (buf + " " + part).strip()
            if buf and len(words(candidate)) / wps > MAX_BEAT:
                beats.append(buf)
                buf = part
            else:
                buf = candidate
        if buf:
            beats.append(buf)
    return beats


def analyse(raw, wpm=145, target=None):
    wps = wpm / 60.0
    beats = split_beats(raw, wps)
    if not beats:
        return None

    rows, clock = [], 0.0
    for i, text in enumerate(beats):
        n = len(words(text))
        dur = n / wps
        rows.append({
            "n": i + 1,
            "start": round(clock, 2),
            "dur": round(dur, 2),
            "words": n,
            "text": text,
            "concrete": len(CONCRETE_RE.findall(text)),
            "label": "",
            "flags": [],
        })
        clock += dur
    total = clock

    for r in rows:
        if r["n"] == 1 or r["start"] + r["dur"] <= HOOK_WINDOW:
            r["label"] = "HOOK"
    rows[-1]["label"] = "CTA" if rows[-1]["label"] != "HOOK" else "HOOK/CTA"
    half = total / 2
    for r in rows:
        if not r["label"] and r["start"] <= half < r["start"] + r["dur"]:
            r["label"] = "TENGAH"

    notes = []
    if rows[0]["dur"] > HOOK_WINDOW:
        rows[0]["flags"].append(f"hook memakan {rows[0]['dur']:.1f} dtk, lewat batas {HOOK_WINDOW:.0f} dtk")
        notes.append(
            f"Beat 1 butuh {rows[0]['dur']:.1f} dtk untuk diucapkan. Pangkas jadi "
            f"{int(HOOK_WINDOW * wps)} kata atau kurang supaya hook mendarat sebelum orang swipe."
        )
    if rows[0]["concrete"] == 0:
        notes.append(
            "Beat 1 belum punya angka atau nama spesifik. Hook tanpa hal konkret paling gampang di-skip."
        )

    for r in rows:
        if r["dur"] > MAX_BEAT:
            r["flags"].append(f"{r['dur']:.1f} dtk di satu beat")
    long_beats = [r["n"] for r in rows if r["dur"] > MAX_BEAT]
    if long_beats:
        notes.append(
            f"Beat {', '.join(map(str, long_beats))} lewat dari {MAX_BEAT:.0f} dtk. "
            "Pecah jadi dua kalimat atau ganti visual/angle kamera di tengahnya."
        )

    run, start = 0, None
    for r in rows:
        if r["concrete"] == 0:
            run += 1
            start = start if start is not None else r["n"]
            if run == ABSTRACT_RUN:
                notes.append(
                    f"Beat {start}-{r['n']} tidak punya detail konkret. "
                    "Masukkan angka, nama, atau harga di salah satunya."
                )
        else:
            run, start = 0, None

    first = {w.lower() for w in words(rows[0]["text"]) if w.lower() not in STOPWORDS}
    last = {w.lower() for w in words(rows[-1]["text"]) if w.lower() not in STOPWORDS}
    loop = sorted(pretty(w) for w in first & last)
    if loop:
        notes.append(
            f'Loop bagus: beat terakhir mengulang "{", ".join(loop[:3])}" dari hook. '
            "Nonton ulang = reach gratis."
        )
    else:
        notes.append(
            "Belum ada loop. Beat terakhir tidak mengulang kata kunci dari hook, jadi ending terasa putus. "
            "Mengulang satu kata dari beat 1 adalah cara termurah memancing replay."
        )

    if target:
        delta = total - target
        if abs(delta) <= target * 0.1:
            notes.append(f"Durasi pas target ({total:.1f} dtk dari target {target} dtk).")
        elif delta > 0:
            notes.append(f"Kelebihan {delta:.1f} dtk dari target. Potong sekitar {int(delta * wps)} kata.")
        else:
            notes.append(
                f"Kurang {-delta:.1f} dtk dari target. Tambah sekitar {int(-delta * wps)} kata "
                "atau biarkan pendek. Lebih pendek biasanya lebih bagus."
            )

    return {
        "wpm": wpm,
        "target": target,
        "total_seconds": round(total, 2),
        "total_words": sum(r["words"] for r in rows),
        "beats": rows,
        "notes": notes,
    }


def render(a, out=sys.stdout):
    head = (
        f"BEAT SHEET  ·  {a['total_words']} kata  ·  ~{a['total_seconds']:.1f} dtk "
        f"di {a['wpm']} wpm" + (f"  ·  target {a['target']} dtk" if a["target"] else "")
    )
    print("\n" + head, file=out)
    print("=" * max(len(head), 72), file=out)
    for r in a["beats"]:
        label = f"{r['label']:<8}" if r["label"] else " " * 8
        print(f"  {tc(r['start'])}  {r['dur']:4.1f}s  {label}{r['text']}", file=out)
        for f in r["flags"]:
            print(f"  {'':>6}  {'':>5}  {'':<8}^ {f}", file=out)
    print("-" * max(len(head), 72), file=out)
    for n in a["notes"]:
        print(f"  - {n}", file=out)
    print("", file=out)


def main():
    ap = argparse.ArgumentParser(description="Ubah skrip Reel menjadi beat sheet berwaktu.")
    ap.add_argument("input", nargs="?", default="-", help="file skrip, atau - untuk stdin")
    ap.add_argument("--wpm", type=float, default=145, help="kecepatan bicara (default 145 wpm Indonesia)")
    ap.add_argument("--target", type=float, help="target durasi dalam detik")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
    a = analyse(raw, wpm=args.wpm, target=args.target)
    if not a:
        print("skrip kosong", file=sys.stderr)
        sys.exit(2)
    if args.json:
        print(json.dumps(a, indent=2, ensure_ascii=False))
    else:
        render(a)
    sys.exit(0)


if __name__ == "__main__":
    main()
