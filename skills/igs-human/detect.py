#!/usr/bin/env python3
"""
detect.py - panel 5 pengecekan lokal untuk menilai seberapa "bau mesin" atau
"terasa manusia" sebuah draf Bahasa Indonesia.

Apa ini: lima heuristik lokal (variasi panjang kalimat, kekonkretan, kepadatan
kosakata klise/slop, sidik jari tipografi, dan gaya suara natural Indonesia).
Semua dihitung di mesinmu sendiri. Tidak ada yang diunggah.

Apa ini BUKAN: bukan GPTZero, Originality, Copyleaks, atau Turnitin, dan tidak
mengklaim "100% lolos detektor". Tujuannya memastikan tulisan enak dibaca dan
natural diucapkan audiens Indonesia.

Penggunaan:
  python3 detect.py draft.txt
  pbpaste | python3 detect.py -
  python3 detect.py draft.txt --json
  python3 detect.py before.txt after.txt      # bandingkan sebelum & sesudah
"""

import argparse
import json
import os
import re
import statistics
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
LEX = os.path.join(HERE, "slop.json")

SENT_RE = re.compile(r"[^.!?\n]+[.!?]*")
WORD_RE = re.compile(r"[A-Za-z'-]+")
# Sinyal bahasa lisan/natural Indonesia (pengganti kontraksi Inggris)
NATURAL_ID = re.compile(
    r"\b(nggak|gak|ga|udah|aja|banget|bikin|gimana|emang|kayak|kayaknya|"
    r"soalnya|makanya|cuma|cuman|padahal|malah|justru|nih|sih|deh|dong|"
    r"kok|kan|pas|nyoba|dapet|beneran|ngomong|liat|pake|pakai|buat)\b",
    re.IGNORECASE,
)
PRONOUNS = re.compile(
    r"\b(aku|gue|gw|saya|kita|kami|kamu|lo|lu|kalian|anda|kakak|kak|ku|mu)\b",
    re.IGNORECASE,
)
NUMBERS = re.compile(
    r"(?:rp\.?\s?\d[\d.,]*|\$\s?\d[\d,]*|\b\d[\d.,]*%?\b)",
    re.IGNORECASE,
)
PROPER = re.compile(r"(?<![.!?]\s)(?<!^)\b[A-Z][a-z]{2,}\b", re.MULTILINE)


def clamp(n):
    return max(0.0, min(100.0, n))


def scale(value, human, machine):
    if human == machine:
        return 50.0
    return clamp((value - machine) / (human - machine) * 100)


def sentences(text):
    return [s.strip() for s in SENT_RE.findall(text) if len(s.split()) > 2]


def words(text):
    return WORD_RE.findall(text)


def check_burstiness(text):
    """Manusia menulis kalimat pendek-panjang bergantian. Mesin cenderung rata."""
    lens = [len(s.split()) for s in sentences(text)]
    if len(lens) < 4:
        return 50.0, "terlalu pendek untuk dinilai (< 4 kalimat)"
    mean = statistics.mean(lens)
    cv = statistics.pstdev(lens) / mean if mean else 0
    score = scale(cv, human=0.68, machine=0.22)
    return score, f"variasi {cv:.2f} dari {len(lens)} kalimat (target 0.50+)"


def check_specificity(text):
    """Angka, nominal Rupiah, dan nama nyata. Tulisan AI cenderung abstrak."""
    w = words(text)
    if len(w) < 25:
        return 50.0, "terlalu pendek untuk dinilai (< 25 kata)"
    per100 = 100 / len(w)
    hits = len(NUMBERS.findall(text)) + len(set(PROPER.findall(text)))
    density = hits * per100
    score = scale(density, human=6.0, machine=0.5)
    return score, f"{hits} penanda konkret, {density:.1f} per 100 kata (target 4+)"


def check_slop(text, lex):
    """Kepadatan kata klise / bau AI berdasarkan slop.json."""
    w = words(text)
    if not w:
        return 50.0, "kosong"
    hits, found = 0, []
    for entry in lex["words"] + lex["phrases"]:
        pattern = re.compile(
            r"\b" + re.escape(entry["find"]).replace(r"\ ", r"\s+") + r"\b",
            re.IGNORECASE,
        )
        n = len(pattern.findall(text))
        if n:
            hits += n
            found.append(entry["find"])
    density = hits * 100 / len(w)
    score = scale(density, human=0.0, machine=4.0)
    detail = f"{hits} istilah klise/slop, {density:.1f} per 100 kata"
    if found:
        detail += " (" + ", ".join(sorted(found)[:4]) + (", ..." if len(found) > 4 else "") + ")"
    return score, detail


def check_fingerprint(text):
    """Karakter yang tidak keluar dari keyboard HP biasa."""
    invisible = sum(1 for c in text if unicodedata.category(c) == "Cf")
    em = text.count("—")
    curly = sum(text.count(c) for c in "‘’“”")
    ellip = text.count("…")
    nbsp = sum(text.count(c) for c in "\u00a0\u202f\u2009")
    total = invisible * 4 + em * 2 + curly + ellip + nbsp
    per1k = total * 1000 / max(len(text), 1)
    score = scale(per1k, human=0.0, machine=12.0)
    detail = (
        f"{invisible} tak terlihat, {em} em dash, {curly} kutip lengkung, "
        f"{ellip} elipsis, {nbsp} spasi khusus"
    )
    return score, detail


def check_voice(text, lex):
    """Gaya bahasa lisan Indonesia, kata ganti personal, dan pola struktural AI."""
    w = words(text)
    if len(w) < 25:
        return 50.0, "terlalu pendek untuk dinilai (< 25 kata)"
    per100 = 100 / len(w)
    natural = len(NATURAL_ID.findall(text)) * per100
    person = len(PRONOUNS.findall(text)) * per100
    tells = 0
    names = []
    for s in lex["structures"]:
        try:
            n = len(re.compile(s["regex"], re.MULTILINE).findall(text))
        except re.error:
            continue
        if n:
            tells += n
            names.append(s["id"])
    bullets = [len(b.split()) for b in re.findall(r"(?m)^\s*[-*•]\s+(.+)$", text)]
    uniform = len(bullets) >= 3 and statistics.pstdev(bullets) < 1.6
    score = (
        scale(natural, human=4.0, machine=0.0) * 0.35
        + scale(person, human=7.0, machine=1.0) * 0.35
        + clamp(100 - tells * 22) * 0.30
    )
    if uniform:
        score -= 12
        names.append("bullet-seragam")
    detail = (
        f"{natural:.1f} penanda lisan, {person:.1f} kata ganti personal "
        f"per 100 kata, {tells} pola AI"
    )
    if names:
        detail += " [" + ", ".join(names[:4]) + "]"
    return clamp(score), detail


CHECKS = ["BURSTINESS", "SPECIFICITY", "SLOP DENSITY", "FINGERPRINT", "VOICE"]


def run(text, lex):
    results = {
        "BURSTINESS": check_burstiness(text),
        "SPECIFICITY": check_specificity(text),
        "SLOP DENSITY": check_slop(text, lex),
        "FINGERPRINT": check_fingerprint(text),
        "VOICE": check_voice(text, lex),
    }
    scores = [results[c][0] for c in CHECKS]
    overall = statistics.mean(scores) * 0.6 + min(scores) * 0.4
    verdict = (
        "LOLOS"
        if overall >= 70 and min(scores) >= 55
        else ("TINJAU" if overall >= 50 else "TERDETEKSI")
    )
    return results, overall, verdict


def bar(score, width=24):
    filled = round(score / 100 * width)
    return "#" * filled + "." * (width - filled)


def render(results, overall, verdict, label=None, out=sys.stdout):
    title = "PANEL DETEKSI GAYA AI" + (f"  -  {label}" if label else "")
    print("\n" + title, file=out)
    print("=" * max(len(title), 64), file=out)
    for name in CHECKS:
        score, detail = results[name]
        print(f"  {name:<13} {bar(score)} {score:5.1f}", file=out)
        print(f"  {'':<13} {detail}", file=out)
    print("-" * 64, file=out)
    print(f"  {'SKOR MANUSIA':<13} {bar(overall)} {overall:5.1f}   {verdict}", file=out)
    if verdict != "LOLOS":
        weakest = min(CHECKS, key=lambda c: results[c][0])
        print(f"\n  Sinyal terlemah: {weakest}. Perbaiki bagian itu dulu.", file=out)
    print("", file=out)


def main():
    ap = argparse.ArgumentParser(description="Menilai seberapa alami sebuah draf Bahasa Indonesia.")
    ap.add_argument("input", nargs="?", default="-", help="file, atau - untuk stdin")
    ap.add_argument("compare", nargs="?", help="file kedua untuk perbandingan sebelum/sesudah")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--lexicon", default=LEX)
    args = ap.parse_args()

    lex = json.load(open(args.lexicon, encoding="utf-8"))
    read = lambda p: sys.stdin.read() if p == "-" else open(p, encoding="utf-8").read()

    targets = [(args.input, read(args.input))]
    if args.compare:
        targets.append((args.compare, read(args.compare)))

    payload = []
    for name, text in targets:
        results, overall, verdict = run(text, lex)
        payload.append({
            "source": name,
            "checks": {k: {"score": round(v[0], 1), "detail": v[1]} for k, v in results.items()},
            "human_score": round(overall, 1),
            "verdict": verdict,
        })

    if args.json:
        print(json.dumps(payload if args.compare else payload[0], indent=2, ensure_ascii=False))
        return

    for (name, text), p in zip(targets, payload):
        results, overall, verdict = run(text, lex)
        render(results, overall, verdict, label=os.path.basename(name) if args.compare else None)
    if args.compare:
        a, b = payload
        delta = b["human_score"] - a["human_score"]
        print(
            f"  {a['human_score']:.1f} {a['verdict']}  ->  "
            f"{b['human_score']:.1f} {b['verdict']}   ({delta:+.1f})\n"
        )

    sys.exit(0 if payload[-1]["verdict"] == "LOLOS" else 1)


if __name__ == "__main__":
    main()
