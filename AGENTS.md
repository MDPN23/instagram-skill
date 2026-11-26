# AGENTS.md — Instagram Skill Indonesia (`igs-*`)

Instruksi universal untuk semua AI coding agent (**OpenAI Codex, Kimi, OpenCode, Cursor, Windsurf, GitHub Copilot, Claude Code, Gemini CLI, dan model lainnya**).

## Tentang Repositori Ini

Paket ini berisi **13 skill asisten Instagram (`igs-*`) khusus audiens Indonesia** (kreator personal, bisnis/UMKM, dan agency) beserta **6 skrip Python lokal** tanpa dependency eksternal dan tanpa API key.

## Prinsip Wajib (Tidak Bisa Ditawar)

1. **100% Assistive (Human-in-the-Loop):** Jangan pernah membuat bot auto-posting, auto-comment, auto-DM, atau scraping massal. Semua skill berakhir pada draf siap salin atau rekomendasi. User yang menyetujui dan mem-posting sendiri.
2. **Jangan pernah login ke Instagram atas nama user** dan jangan pernah meminta password.
3. **Jangan pernah mengarang angka/bukti.** Jika data nyata belum tersedia di `voice.md` atau input user, tulis `{{angka kamu}}` dan beri tanda.
4. **Jalankan skrip Python yang tersedia.** Jangan mengira-ngira skor hook, durasi skrip, panjang caption, atau skor humanisasi jika skripnya ada di folder skill.

## Lokasi Profil Suara & Data User

Gunakan urutan resolusi direktori berikut (model-agnostik):
1. `$IGS_HOME` (jika environment variable diset)
2. `~/.instagram-id/` (default universal)
3. `~/.claude/instagram-id/` (fallback kompatibilitas)

File yang dibaca/ditulis di direktori data tersebut:
- `voice.md` — Profil suara utama (register bahasa Indonesia, gaya kamera, bukti nyata, CTA).
- `clients/<nama-klien>.md` — Profil suara per klien (khusus agency/multi-akun).
- `swipe.md` — Hasil riset outlier dari `igs-viral`.
- `plan.md` — Rencana konten mingguan dari `igs-plan`.
- `log.md` — Catatan postingan & interaksi untuk bahan `igs-audit`.

## Peta 13 Skill (`skills/igs-*`)

Saat user memanggil command `/igs-*` (atau meminta tugas yang sesuai), baca file `SKILL.md` terkait terlebih dahulu lalu ikuti alurnya:

| Command | File Instruksi | Skrip / Data Pendukung |
| --- | --- | --- |
| `/igs-reel` | `skills/igs-reel/SKILL.md` | `hooks.json`, `hookscore.py`, `beats.py` |
| `/igs-viral` | `skills/igs-viral/SKILL.md` | `swipe.py` |
| `/igs-caption` | `skills/igs-caption/SKILL.md` | `caption.py` |
| `/igs-carousel` | `skills/igs-carousel/SKILL.md` | — |
| `/igs-story` | `skills/igs-story/SKILL.md` | — |
| `/igs-profile` | `skills/igs-profile/SKILL.md` | `rubric.json` |
| `/igs-plan` | `skills/igs-plan/SKILL.md` | — |
| `/igs-human` | `skills/igs-human/SKILL.md` | `slop.json`, `humanize.py`, `detect.py` |
| `/igs-comment` | `skills/igs-comment/SKILL.md` | — |
| `/igs-reply` | `skills/igs-reply/SKILL.md` | — |
| `/igs-dm` | `skills/igs-dm/SKILL.md` | — |
| `/igs-repurpose` | `skills/igs-repurpose/SKILL.md` | — |
| `/igs-audit` | `skills/igs-audit/SKILL.md` | — |

## Menjalankan 6 Skrip Python (Zero Dependency)

Semua skrip memakai Python 3 standard library dan menerima input file atau stdin (`-`):

```bash
python3 skills/igs-reel/hookscore.py hooks.txt
python3 skills/igs-reel/beats.py script.txt --target 30
python3 skills/igs-caption/caption.py caption.txt --keywords "kata kunci 1,kata kunci 2"
python3 skills/igs-human/humanize.py draft.txt --report
python3 skills/igs-human/detect.py before.txt after.txt
python3 skills/igs-viral/swipe.py captured.tsv --out ~/.instagram-id/swipe.md
```
