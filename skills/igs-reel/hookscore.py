#!/usr/bin/env python3
"""
hookscore.py - menilai baris pertama Reel (hook) Bahasa Indonesia berdasarkan
lima properti utama, dan mengurutkan beberapa opsi hook sekaligus.

Apa ini: lima heuristik lokal yang berjalan langsung di mesinmu dari teks saja.
Mengukur panjang ucap (target <= 3 detik), konkret/spesifik, taruhan/ketegangan,
posisi payload di awal kalimat, dan apakah menyapa penonton secara langsung.

Apa ini BUKAN: peramal views. Gunakan untuk membuang hook yang jelas-jelas lemah
(salam pembuka, basa-basi, abstrak, kepanjangan) sebelum kamu syuting. Setelah
tayang, selalu percaya grafik retensi asli di Instagram Insights.

Skor tiap pengecekan: 0 sampai 100 (makin tinggi makin kuat).

Penggunaan:
  python3 hookscore.py hooks.txt              # satu hook per baris, diurutkan
  python3 hookscore.py --hook "Gue rugi Rp 18 juta gara-gara satu pasal kontrak."
  pbpaste | python3 hookscore.py -
  python3 hookscore.py hooks.txt --json
"""

import argparse
import json
import re
import statistics
import sys

WORD_RE = re.compile(r"[A-Za-z0-9$%'’-]+")
NUMBER_RE = re.compile(
    r"(?:rp\.?\s?\d[\d.,]*|\$\s?\d[\d,]*)(?:\s?(?:rb|ribu|jt|juta|m|miliar|k))?"
    r"|\b\d[\d.,]*\s?(?:%|persen|rb|ribu|jt|juta|m\b|k\b|x\b"
    r"|detik|dtk|menit|mnt|jam|hari|minggu|bulan|tahun|thn)?",
    re.IGNORECASE,
)
PROPER_RE = re.compile(r"(?<!^)\b[A-Z][a-z]{2,}\b")
HASHTAG_RE = re.compile(r"(?:^|\s)#\w+")
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF☀-➿]")

# Bilangan lisan dalam Bahasa Indonesia. "satu" sengaja tidak dimasukkan karena
# sering cuma jadi pengisi kalimat ("salah satu").
SPOKEN_NUMBERS = {
    "nol", "dua", "tiga", "empat", "lima", "enam", "tujuh", "delapan",
    "sembilan", "sepuluh", "sebelas", "dua belas", "limabelas", "duapuluh",
    "puluh", "puluhan", "ratus", "ratusan", "ribu", "ribuan", "juta",
    "jutaan", "miliar", "setengah", "seperempat", "ganda",
}
MONEY_WORDS = {
    "rupiah", "rp", "juta", "ribu", "miliar", "persen", "omzet", "omset",
    "profit", "untung", "rugi", "boncos", "gaji", "modal", "harga", "biaya",
    "tagihan", "cicilan", "dolar", "dollar",
}

# Kata yang memunculkan ketegangan, risiko, biaya, atau kontras.
STAKES = {
    "stop", "berhenti", "jangan", "jgn", "salah", "keliru", "kesalahan",
    "kebalik", "rugi", "boncos", "hilang", "hangus", "gagal", "flop", "sepi",
    "jebakan", "bocor", "kebocoran", "rusak", "turun", "anjlok", "drop",
    "jarang", "nggak", "gak", "ga", "tidak", "bukan", "tanpa", "belum",
    "resign", "dipecat", "dihapus", "hapus", "bunuh", "ganti", "gantiin",
    "potong", "pangkas", "gratis", "bayar", "mahal", "murah", "hemat",
    "banned", "blokir", "diblokir", "restrict", "terburuk", "benci", "buang",
    "tipu", "penipuan", "bohong", "mitos", "fakta", "rahasia", "bocoran",
    "contek", "sebelum", "sampai", "malah", "justru", "padahal", "tapi",
    "kecuali", "masalah", "risiko", "bahaya", "awas", "hati-hati", "nyesel",
    "menyesal", "cuma", "hanya", "versus", "vs", "lawan", "ternyata",
    "refund", "komplain", "batal", "ditolak",
}

# Pembuka lemah yang membuang detik pertama tanpa isi.
WEAK_OPENERS = [
    "halo", "hai", "hi", "hey", "assalamualaikum", "selamat", "oke", "ok",
    "jadi", "jadi gini", "nah", "guys", "gaes", "teman-teman", "temen-temen",
    "semuanya", "jujur", "sebenarnya", "pada dasarnya", "di video",
    "di konten", "kali ini", "hari ini", "aku mau", "gue mau", "saya mau",
    "kita akan", "pernah nggak", "pernahkah", "apakah kamu", "tahukah kamu",
    "yuk", "mari", "coba deh",
]

# Kata perintah yang kuat di posisi awal kalimat.
IMPERATIVES = {
    "stop", "berhenti", "jangan", "jgn", "contek", "copas", "hapus", "coba",
    "liat", "lihat", "tonton", "baca", "simpan", "save", "pakai", "ganti",
    "bikin", "buat", "tulis", "kirim", "ambil", "mulai", "cek", "beresin",
    "perbaiki", "hindari", "tinggalin",
}

DEALBREAKERS = [
    (
        re.compile(r"(?i)^\s*(?:stop scrolling|jangan di-?skip|tunggu dulu,?\s*jangan skip)"),
        "Dibuka dengan 'jangan di-skip' / 'stop scrolling'. Meminta perhatian justru tanda hook belum kuat.",
    ),
    (
        re.compile(r"(?i)\b(?:di video kali ini|di konten kali ini|(?:gue|aku|saya) mau (?:bahas|sharing|kasih tahu)|kali ini kita akan membahas)\b"),
        "Pengantar video klise. Hapus saja dan langsung mulai dari inti/payoff.",
    ),
    (
        re.compile(r"(?i)^\s*(?:halo|hai|hi|hey|selamat (?:pagi|siang|sore|malam|datang)|assalamualaikum)\b"),
        "Salam pembuka. Penonton di feed tidak datang untuk disapa.",
    ),
    (
        HASHTAG_RE,
        "Ada hashtag di dalam hook. Hashtag tempatnya di bagian paling bawah caption.",
    ),
    (
        EMOJI_RE,
        "Ada emoji di dalam hook. Teks layar berukuran besar butuh kata yang jelas, bukan emoji.",
    ),
]


def clamp(n):
    return max(0.0, min(100.0, n))


def words(text):
    # Gabungkan "Rp 18.000.000" atau "18.000" supaya tidak terpecah jadi banyak kata
    cleaned = re.sub(r"(?<=\d)[.,](?=\d)", "", text)
    cleaned = re.sub(r"\bRp\.?\s+(?=\d)", "Rp", cleaned, flags=re.IGNORECASE)
    return WORD_RE.findall(cleaned)


def check_length(text):
    """Hook harus mendarat sebelum jempol menggeser. Target ~2-3 detik (~145 WPM)."""
    w = words(text)
    n = len(w)
    secs = n / 2.42  # ~145 kata per menit (lisan Bahasa Indonesia)
    chars = len(text.strip())
    if 5 <= n <= 12:
        score = 100.0
    elif n < 5:
        score = clamp(100 - (5 - n) * 20)
    else:
        score = clamp(100 - (n - 12) * 11)
    if chars > 68:  # lebih dari ~2 baris teks besar di layar
        score -= 12
    return clamp(score), f"{n} kata, {chars} karakter, ~{secs:.1f} dtk diucapkan (ideal 5-12 kata)"


def check_specificity(text):
    """Satu angka atau nama nyata jauh lebih kuat daripada tiga kata sifat abstrak."""
    nums = [n.strip() for n in NUMBER_RE.findall(text) if n.strip()]
    propers = set(PROPER_RE.findall(text))
    low = [w.lower().strip("'’") for w in words(text)]
    spoken = [w for w in low if w in SPOKEN_NUMBERS or w in MONEY_WORDS]
    hits = len(nums) + len(propers) + len(spoken)
    score = 15.0 if hits == 0 else clamp(45 + hits * 30)
    found = ", ".join(nums[:2] + sorted(propers)[:2] + spoken[:2])
    return score, (
        f"{hits} penanda konkret"
        + (f": {found}" if found else " - tidak ada angka, nama, atau hal terukur")
    )


def check_stakes(text):
    """Ketegangan, biaya, kontras, atau risiko yang bikin orang mau nonton lanjut."""
    w = [x.lower().strip("'’") for x in words(text)]
    hits = [x for x in w if x in STAKES]
    markers = sorted(set(hits))
    if re.search(r"(?:rp\.?\s?\d|\$\s?\d|\d+\s?(?:rb|ribu|jt|juta|m\b))", text, re.IGNORECASE):
        markers.append("nominal/harga")
    n = len(markers)
    score = {0: 20.0, 1: 70.0}.get(n, 100.0)
    detail = f"{n} penanda tensi" + (
        f": {', '.join(markers[:4])}" if markers else " - belum ada taruhan/tensi di kalimat ini"
    )
    return clamp(score), detail


def check_frontload(text):
    """Kata yang paling menarik tidak boleh baru muncul di kata ke-9."""
    w = words(text)
    if not w:
        return 0.0, "kosong"
    low = [x.lower().strip("'’") for x in w]
    opener = " ".join(low[:2])
    penalty = 0
    hit_opener = None
    for weak in WEAK_OPENERS:
        if opener.startswith(weak) or low[0] == weak:
            penalty, hit_opener = 30, weak
            break
    payload = None
    for i, token in enumerate(low):
        if (
            token in STAKES
            or token in SPOKEN_NUMBERS
            or token in MONEY_WORDS
            or NUMBER_RE.match(w[i])
            or (i and PROPER_RE.match(w[i]))
        ):
            payload = i
            break
    if payload is None:
        base = 30.0
        where = "belum ada kata kunci berbobot di baris ini"
    elif payload <= 3:
        base = 100.0
        where = f"payload muncul di kata ke-{payload + 1}"
    elif payload <= 6:
        base = 70.0
        where = f"payload di kata ke-{payload + 1}, bisa dimajukan lagi"
    else:
        base = 40.0
        where = f"payload di kata ke-{payload + 1}, terlalu telat"
    detail = where + (f'; pembuka lemah "{hit_opener}"' if hit_opener else "")
    return clamp(base - penalty), detail


def check_address(text):
    """Diarahkan langsung ke penonton, atau melayang di udara."""
    low = text.lower()
    w = [x.lower().strip("'’") for x in words(text)]
    if re.search(r"\b(kamu|kalian|lo|lu|anda|kakak|kak|owner|klienmu|bisnismu|akunmu|reelmu|reelsmu)\b", low):
        return 100.0, "langsung bicara ke penonton"
    if w and w[0] in IMPERATIVES:
        return 90.0, f'pembuka kalimat perintah ("{w[0]}")'
    if re.search(r"\b(gue|gw|aku|saya|kami|kita|ku)\b", low):
        return 70.0, "orang pertama, belum menyebut penonton secara langsung"
    return 35.0, "orang ketiga, terasa kurang personal"


CHECKS = ["LENGTH", "SPECIFICITY", "STAKES", "FRONTLOAD", "ADDRESS"]


def run(text):
    results = {
        "LENGTH": check_length(text),
        "SPECIFICITY": check_specificity(text),
        "STAKES": check_stakes(text),
        "FRONTLOAD": check_frontload(text),
        "ADDRESS": check_address(text),
    }
    flags = [msg for pattern, msg in DEALBREAKERS if pattern.search(text)]
    scores = [results[c][0] for c in CHECKS]
    overall = statistics.mean(scores) * 0.6 + min(scores) * 0.4 - len(flags) * 15
    overall = clamp(overall)
    verdict = (
        "KUAT"
        if overall >= 70 and min(scores) >= 55 and not flags
        else ("CUKUP" if overall >= 50 else "LEMAH")
    )
    return results, overall, verdict, flags


def bar(score, width=24):
    filled = round(score / 100 * width)
    return "#" * filled + "." * (width - filled)


def render_one(text, results, overall, verdict, flags, out=sys.stdout):
    print("\nSKOR HOOK", file=out)
    print("=" * 64, file=out)
    print(f'  "{text.strip()}"\n', file=out)
    for name in CHECKS:
        score, detail = results[name]
        print(f"  {name:<13} {bar(score)} {score:5.1f}", file=out)
        print(f"  {'':<13} {detail}", file=out)
    print("-" * 64, file=out)
    print(f"  {'SKOR HOOK':<13} {bar(overall)} {overall:5.1f}   {verdict}", file=out)
    for f in flags:
        print(f"\n  DEALBREAKER  {f}", file=out)
    if verdict != "KUAT":
        weakest = min(CHECKS, key=lambda c: results[c][0])
        print(f"\n  Titik terlemah: {weakest}. Perbaiki bagian itu lalu uji lagi.", file=out)
    print("", file=out)


def render_table(rows, out=sys.stdout):
    print("\nPERINGKAT HOOK\n" + "=" * 78, file=out)
    for i, r in enumerate(rows, 1):
        mark = "->" if i == 1 else "  "
        hook = r["hook"] if len(r["hook"]) <= 60 else r["hook"][:57] + "..."
        print(f"{mark} {r['score']:5.1f} {r['verdict']:<6} {hook}", file=out)
        print(f"        terlemah: {r['weakest']} ({r['checks'][r['weakest']]['score']:.0f})", file=out)
        for f in r["flags"]:
            print(f"        dealbreaker: {f}", file=out)
    print("\nPakai yang paling atas. Kalau skor tertingginya di bawah 50, tulis ulang hook-nya.\n", file=out)


def main():
    ap = argparse.ArgumentParser(description="Menilai hook Reel Bahasa Indonesia pada 5 properti.")
    ap.add_argument("input", nargs="?", default="-", help="file berisi satu hook per baris, atau - untuk stdin")
    ap.add_argument("--hook", help="nilai satu hook langsung dari command line")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    if args.hook:
        lines = [args.hook]
    else:
        raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
        lines = [l.strip() for l in raw.splitlines() if l.strip()]
    if not lines:
        print("tidak ada hook untuk dinilai", file=sys.stderr)
        sys.exit(2)

    payload = []
    for line in lines:
        results, overall, verdict, flags = run(line)
        payload.append({
            "hook": line,
            "checks": {k: {"score": round(v[0], 1), "detail": v[1]} for k, v in results.items()},
            "weakest": min(CHECKS, key=lambda c: results[c][0]),
            "flags": flags,
            "score": round(overall, 1),
            "verdict": verdict,
        })

    if args.json:
        print(json.dumps(payload if len(payload) > 1 else payload[0], indent=2, ensure_ascii=False))
        return

    if len(payload) == 1:
        results, overall, verdict, flags = run(lines[0])
        render_one(lines[0], results, overall, verdict, flags)
    else:
        render_table(sorted(payload, key=lambda r: -r["score"]))

    sys.exit(0 if max(p["score"] for p in payload) >= 70 else 1)


if __name__ == "__main__":
    main()
