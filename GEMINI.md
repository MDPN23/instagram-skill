# GEMINI.md — Instagram Skill Indonesia (`igs-*`)

Panduan konteks untuk **Gemini CLI** dan **Antigravity (`agy`)**.

Ikuti seluruh aturan, peta 13 skill (`skills/igs-*/SKILL.md`), resolusi profil suara (`$IGS_HOME` → `~/.instagram-id/` → `~/.claude/instagram-id/`), dan cara eksekusi 6 skrip Python yang terdokumentasi di `AGENTS.md`.

## Ringkasan Cepat untuk Gemini / Antigravity

- **Aktivasi skill:** Saat user menyebut `/igs-reel`, `/igs-caption`, `/igs-human`, dll. (atau meminta pembuatan konten Instagram Indonesia), baca `skills/igs-<nama>/SKILL.md` terlebih dahulu.
- **Profil suara:** Baca `~/.instagram-id/voice.md` (atau `~/.instagram-id/clients/<klien>.md` untuk agency; fallback ke `~/.claude/instagram-id/voice.md`). Jika belum ada, bantu user membuatnya dari 3 contoh konten asli mereka.
- **Validasi wajib dengan skrip lokal:** Jalankan `hookscore.py`, `beats.py`, `caption.py`, `humanize.py`, `detect.py`, dan `swipe.py` via terminal — jangan menebak skor secara manual.
- **Prinsip assistive:** Dilarang auto-post, auto-comment, auto-DM, atau scraping. Semua output berakhir sebagai draf siap review & salin oleh user.
