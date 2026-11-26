#!/usr/bin/env python3
"""
caption.py - memeriksa (lint) caption Instagram Bahasa Indonesia dan menampilkan
persis 125 karakter pertama yang muncul di feed sebelum "... lainnya".

Penggunaan:
  python3 caption.py caption.txt
  python3 caption.py caption.txt --keywords "desain kemasan,branding umkm"
  pbpaste | python3 caption.py -
  python3 caption.py caption.txt --json
"""

import argparse
import json
import re
import sys
import textwrap

LIMIT = 2200          # Batas keras karakter caption Instagram.
TRUNCATE = 125        # Perkiraan potongan sebelum "... lainnya".
HASHTAG_LIMIT = 5     # Batas resmi Instagram sejak 18 Desember 2025 (maks 5 tag).

HASHTAG_RE = re.compile(r"(?:^|\s)(#[A-Za-z0-9_]+)")
MENTION_RE = re.compile(r"(?:^|\s)(@[A-Za-z0-9_.]+)")
LINK_RE = re.compile(
    r"https?://\S+|\bwww\.\S+|\b[a-z0-9-]+\.(?:com|co\.id|id|co|io|net|org|ai|app|me)/\S*",
    re.IGNORECASE,
)
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF☀-➿←-⇿️]")
CONCRETE_RE = re.compile(
    r"(?:[Rr][Pp]\.?\s?\d|\$\s?\d|\b\d[\d.,]*\b|(?<!^)\b[A-Z][a-z]{2,}\b)",
    re.MULTILINE,
)

ASKS = [
    (re.compile(r"(?i)\b(?:komen|ketik|comment|tulis)\s+(?:kata\s+|\"|')?[A-Z0-9]{2,}\b"), "komen kata kunci"),
    (re.compile(r"(?i)\b(?:dm|chat|inbox|kirim pesan)\s+(?:aku|gue|gw|kami|mimin|kita|saya)?\b"), "kirim DM"),
    (re.compile(r"(?i)\b(?:save|simpan)\s+(?:postingan|konten|reel|reels|dulu|ini|ya)?\b"), "simpan (save)"),
    (re.compile(r"(?i)\b(?:share|bagikan|kirim)\s+(?:ke|postingan|konten|ini)\b"), "bagikan (share)"),
    (re.compile(r"(?i)\bfollow\s+(?:akun|untuk|buat|biar|aku|gue|kami|kita|@)\b"), "follow"),
    (re.compile(r"(?i)\b(?:klik|cek)?\s*link\s+(?:di\s+)?bio\b"), "link di bio"),
    (re.compile(r"(?i)\b(?:geser|swipe)\s+(?:ke\s+)?(?:kiri|kanan|slide|terus|sampai)\b"), "geser / swipe"),
    (re.compile(r"(?i)\b(?:menurutmu|menurut kamu|pilih mana|tim mana|pernah ngalamin|cerita di komen|tulis di komen)\b"), "jawab pertanyaan"),
]

FILLER_TAGS = {
    "#viral", "#fyp", "#fypindo", "#fypindonesia", "#explore", "#explorepage",
    "#foryou", "#foryoupage", "#trending", "#trendingindo", "#instagood",
    "#love", "#follow", "#like4like", "#reels", "#reelsinstagram", "#reelsindo",
    "#reelsindonesia", "#viralreels", "#viralindonesia", "#instadaily",
    "#kontenkreator", "#bisnisonline",
}


def visible_window(text, cut):
    """Apa yang tampil di feed. Instagram memotong di tengah kata, jadi ini juga."""
    flat = text.strip()
    return flat if len(flat) <= cut else flat[:cut]


def render_box(window, truncated, out=sys.stdout, width=52):
    print("\n  YANG TAMPIL DI FEED", file=out)
    print("  +" + "-" * (width + 2) + "+", file=out)
    lines = []
    for raw in window.split("\n"):
        lines.extend(textwrap.wrap(raw, width) or [""])
    for line in lines[:8]:
        print(f"  | {line:<{width}} |", file=out)
    tail = "... lainnya" if truncated else "(seluruh caption tampil)"
    print("  +" + "-" * (width + 2 - len(tail) - 2) + f" {tail} " + "+", file=out)


def analyse(text, cut=TRUNCATE, keywords=None):
    text = text.rstrip()
    stripped = text.strip()
    chars = len(stripped)
    lines = [l for l in stripped.split("\n")]
    first_line = lines[0].strip() if lines else ""
    tags = HASHTAG_RE.findall(stripped)
    mentions = MENTION_RE.findall(stripped)
    links = LINK_RE.findall(stripped)
    emoji = EMOJI_RE.findall(stripped)
    window = visible_window(stripped, cut)
    truncated = chars > cut
    asks = [name for pattern, name in ASKS if pattern.search(stripped)]
    filler = [t for t in tags if t.lower() in FILLER_TAGS]
    keywords = [k.strip() for k in (keywords or []) if k.strip()]

    checks = []

    def add(name, status, detail):
        checks.append({"check": name, "status": status, "detail": detail})

    add(
        "PANJANG",
        "FAIL" if chars > LIMIT else "PASS",
        f"{chars} / {LIMIT} karakter"
        + (f", lewat {chars - LIMIT} karakter" if chars > LIMIT else ""),
    )

    if not first_line:
        add("BARIS PERTAMA", "FAIL", "caption dibuka dengan baris kosong")
    elif first_line.startswith("#") or first_line.startswith("@"):
        add("BARIS PERTAMA", "FAIL", "dibuka dengan hashtag atau mention, padahal itu posisi paling mahal")
    elif len(first_line) > cut:
        add(
            "BARIS PERTAMA",
            "WARN",
            f"{len(first_line)} karakter, jadi terpotong di karakter ke-{cut}. "
            "Aman kalau potongannya bikin penasaran, jelek kalau terpotong nanggung",
        )
    else:
        add("BARIS PERTAMA", "PASS", f"{len(first_line)} karakter, tampil utuh")

    add(
        "HOOK KONKRET",
        "PASS" if CONCRETE_RE.search(window) else "WARN",
        f"{len(CONCRETE_RE.findall(window))} angka/nama di area tampil"
        + ("" if CONCRETE_RE.search(window) else " - belum ada hal terukur sebelum '... lainnya'"),
    )

    if len(tags) > HASHTAG_LIMIT:
        add(
            "HASHTAG",
            "FAIL",
            f"{len(tags)} tag, melewati batas Instagram ({HASHTAG_LIMIT}). "
            "Tag di atas 5 sudah tidak efektif dan terlihat ketinggalan zaman",
        )
    elif len(tags) == HASHTAG_LIMIT and filler:
        add(
            "HASHTAG",
            "WARN",
            f"{len(tags)} tag (batas maksimal), dan {len(filler)} di antaranya terlalu generik. "
            "Pakai semua slot untuk topik spesifik",
        )
    elif filler:
        add(
            "HASHTAG",
            "WARN",
            f"{len(tags)} tag, {len(filler)} terlalu generik ({', '.join(filler[:3])}). "
            "Tag seperti itu tidak menjelaskan topik",
        )
    else:
        add("HASHTAG", "PASS", f"{len(tags)} tag" + (f": {' '.join(tags)}" if tags else ""))

    if not tags:
        add("POSISI TAG", "PASS", "tidak ada hashtag")
    elif any(re.search(r"(?:^|\s)" + re.escape(t) + r"\b", window) for t in tags):
        add("POSISI TAG", "WARN", "ada hashtag di 125 karakter pertama, membuang ruang hook")
    else:
        add("POSISI TAG", "PASS", "hashtag aman di bagian bawah")

    add(
        "LINK MATI",
        "WARN" if links else "PASS",
        f"{len(links)} URL di caption (caption Instagram tidak bisa diklik). Pindahkan ke bio atau DM"
        if links
        else "tidak ada link mati di caption",
    )

    if len(asks) == 1:
        add("SATU CTA", "PASS", f"satu CTA jelas: {asks[0]}")
    elif not asks:
        add("SATU CTA", "WARN", "belum ada CTA. Tentukan satu aksi yang kamu mau dari post ini")
    else:
        add(
            "SATU CTA",
            "WARN",
            f"{len(asks)} CTA sekaligus ({', '.join(asks)}). Minta terlalu banyak = orang tidak melakukan apa-apa",
        )

    density = len(emoji) * 100 / max(chars, 1)
    add(
        "EMOJI",
        "WARN" if density > 4 else "PASS",
        f"{len(emoji)} emoji, {density:.1f} per 100 karakter"
        + (" - terlalu ramai seperti dekorasi" if density > 4 else ""),
    )

    if keywords:
        low = stripped.lower()
        found = [k for k in keywords if k.lower() in low]
        missing = [k for k in keywords if k.lower() not in low]
        in_window = [k for k in found if k.lower() in window.lower()]
        status = "PASS" if not missing else ("WARN" if found else "FAIL")
        add(
            "KATA KUNCI SEO",
            status,
            f"{len(found)}/{len(keywords)} muncul"
            + (f", {len(in_window)} di area tampil" if found else "")
            + (f". Belum ada: {', '.join(missing)}" if missing else ""),
        )

    fails = sum(1 for c in checks if c["status"] == "FAIL")
    warns = sum(1 for c in checks if c["status"] == "WARN")
    verdict = "PERBAIKI" if fails else ("TINJAU" if warns else "SIAP")

    return {
        "characters": chars,
        "limit": LIMIT,
        "truncate_at": cut,
        "visible": window,
        "truncated": truncated,
        "first_line_chars": len(first_line),
        "hashtags": tags,
        "mentions": mentions,
        "links": links,
        "emoji": len(emoji),
        "asks": asks,
        "checks": checks,
        "verdict": verdict,
    }


def render(a, out=sys.stdout):
    head = (
        f"CAPTION LINT  ·  {a['characters']} / {a['limit']} karakter  ·  "
        f"{len(a['hashtags'])} hashtag  ·  {len(a['asks'])} CTA"
    )
    print("\n" + head, file=out)
    print("=" * max(len(head), 64), file=out)
    render_box(a["visible"], a["truncated"], out=out)
    print("", file=out)
    for c in a["checks"]:
        print(f"  {c['status']:<5} {c['check']:<17} {c['detail']}", file=out)
    print("-" * max(len(head), 64), file=out)
    print(f"  STATUS  {a['verdict']}\n", file=out)


def main():
    ap = argparse.ArgumentParser(description="Periksa (lint) caption Instagram Bahasa Indonesia.")
    ap.add_argument("input", nargs="?", default="-", help="file caption, atau - untuk stdin")
    ap.add_argument(
        "--truncate",
        type=int,
        default=TRUNCATE,
        help=f"batas karakter sebelum '... lainnya' (default {TRUNCATE})",
    )
    ap.add_argument("--keywords", default="", help="kata kunci SEO dipisahkan koma")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
    a = analyse(raw, cut=args.truncate, keywords=args.keywords.split(","))
    if args.json:
        print(json.dumps(a, indent=2, ensure_ascii=False))
    else:
        render(a)
    sys.exit(0 if a["verdict"] == "SIAP" else 1)


if __name__ == "__main__":
    main()
