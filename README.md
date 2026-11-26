# Instagram Skill Indonesia (`igs-*`)

Tiga belas skill asisten Instagram khusus **audiens Indonesia** — dirancang untuk **Kreator, Bisnis/UMKM, dan Agency**. Gratis, lisensi MIT, tanpa API key, tanpa login akun, dan **100% assistive (bukan bot)**.

Diadaptasi dari [instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) karya Jake Schincariol, dengan penyesuaian menyeluruh pada bahasa lisan Indonesia, 26 formula hook lokal, kamus anti-"bau AI" Indonesia, 6 skrip Python yang paham nominal Rupiah & gaya bicara lokal, serta budaya interaksi Instagram Indonesia.

> **Prinsip utama: Tidak ada yang di-posting otomatis.** Skill ini membantu kamu meriset, merancang, menulis, memeriksa, dan memoles konten. **Kamu yang review dan kamu yang mem-posting sendiri.**

---

## Kenapa dibuat versi khusus Indonesia?

Menerjemahkan prompt bahasa Inggris mentah-mentah tidak cukup untuk Instagram Indonesia. Paket ini menyesuaikan 3 hal sekaligus:
1. **Skrip Python lokal:** paham format `Rp`, `rb/ribu/jt/juta/M`, bilangan lisan Indonesia, tempo bicara Bahasa Indonesia (`145 WPM`), CTA lokal (*komen kata kunci, cek link di bio, simpan dulu*), hashtag sampah lokal (`#fypindo`, `#reelsindo`), dan penanda bahasa lisan natural.
2. **Data lokal:** 26 formula hook (`hooks.json`) dalam bahasa lisan kreator Indo, kamus klise AI & IG Indo (`slop.json` seperti *"di era digital saat ini"*, *"bukan sekadar X, tapi Y"*, *"jangan di-skip"*, *"halo guys"*), serta rubrik profil 100 poin (`rubric.json`) yang paham konteks WhatsApp, Lynk.id, Pricelist, dan Testimoni.
3. **Register & Multi-Klien:** template `voice.md` mendukung pilihan panggilan (`gue-lo`, `aku-kamu`, `saya-Anda`, `kami-Kakak`, campur Jaksel) dan folder multi-klien khusus **Agency**.

---

## Daftar 13 Command (`igs-*`)

| Command | Fungsi |
| --- | --- |
| `/igs-reel` | Ubah 1 ide jadi skrip Reels: 3 opsi hook dari [26 formula](skills/igs-reel/hooks.json) yang dinilai otomatis, skrip lisan, teks layar terpisah, dan beat sheet berwaktu. |
| `/igs-viral` | Panduan riset manual (tanpa scraping) untuk menemukan konten outlier di niche-mu dan membuat swipe file. |
| `/igs-caption` | Tulis & periksa caption: tampilkan kotak pratinjau 125 karakter sebelum `... lainnya`, cek batas 5 hashtag, SEO, dan satu CTA. |
| `/igs-carousel` | Rancang Carousel 6–10 slide: cover pemancing swipe, isi padat per slide, slide rangkuman, caption Job B, dan panduan ukuran 1080×1350. |
| `/igs-story` | Urutan Story harian 3–7 frame, pemilihan stiker yang tepat, dan alur pancingan DM yang alami. |
| `/igs-profile` | Skor profil Instagram 0–100 berdasarkan [rubrik 12 komponen](skills/igs-profile/rubric.json) + tulis ulang mulai dari yang paling banyak buang poin. |
| `/igs-plan` | Rencana konten mingguan (WIB/WITA/WIT): format, sudut pandang konkret, formula hook, dan daftar 10 akun interaksi harian. |
| `/igs-human` | Bersihkan karakter tak terlihat, tipografi mesin, dan kosakata "bau AI" Indonesia + skor 5 indikator manusia. |
| `/igs-comment` | Buat draf komentar natural di postingan orang lain (9 tipe, anti komentar *"Keren kak 🔥"*). |
| `/igs-reply` | Pilah komentar di postingan sendiri (kata kunci / calon pembeli / substansi / pertanyaan / dukungan / noise) + tandai bahan Reel baru. |
| `/igs-dm` | Draf DM pengiriman kata kunci, pesan hangat, pitch kolaborasi, dan maksimal 2 follow-up. |
| `/igs-repurpose` | Pecah 1 materi panjang (YouTube, podcast, webinar, artikel) jadi jadwal Reels & Carousel seminggu. |
| `/igs-audit` | Evaluasi performa konten yang sudah tayang berdasarkan rasio outlier & *sends per reach*, bukan sekadar views. |

---

## Kompatibilitas Multi-AI & Instalasi Cepat

Paket ini mengikuti standar **Open Agent Skills (`SKILL.md` + `AGENTS.md`)** sehingga bisa langsung dipakai di hampir semua AI agent dan model:

| Platform / AI | Cara Pasang 1 Perintah | Lokasi Skill / Entrypoint |
| --- | --- | --- |
| **Semua Platform Sekaligus** | `./install.sh --all` | Claude + Codex + Gemini + Kimi + Universal |
| **OpenAI Codex CLI** | `./install.sh --codex` | `~/.codex/skills/igs-*` + [AGENTS.md](AGENTS.md) |
| **Gemini CLI / Antigravity** | `./install.sh --gemini` | `~/.gemini/skills/igs-*` + [GEMINI.md](GEMINI.md) |
| **Kimi CLI** | `./install.sh --kimi` | `~/.kimi/skills/igs-*` + [AGENTS.md](AGENTS.md) |
| **Claude Code** | `./install.sh --claude` | `~/.claude/skills/igs-*` + [CLAUDE.md](CLAUDE.md) |
| **OpenCode / Cursor / Windsurf / Lainnya** | `./install.sh --agents` | `~/.agents/skills/igs-*` + [AGENTS.md](AGENTS.md) |
| **Lokal per Proyek** | `./install.sh --local` | `./.agents/skills/igs-*` |
| **Web Chat (ChatGPT, Gemini, Kimi, Claude Web)** | Tanpa install | Salin isi `skills/igs-*/SKILL.md` + `voice.md` ke awal chat |

Tambahkan flag `--symlink` (contoh: `./install.sh --all --symlink`) jika ingin skill otomatis ikut ter-update saat `git pull`.

Semua platform berbagi satu folder profil suara universal di **`~/.instagram-id/`** (bisa diubah via env `IGS_HOME`, dan tetap mendukung fallback `~/.claude/instagram-id/`).

👉 **Baru pertama kali pakai?** Baca panduan langkah demi langkah di **[TUTORIAL.md](TUTORIAL.md)**.

---

## 6 Skrip Python Lokal (Zero Dependency)

Semua berjalan 100% di komputermu tanpa internet dan tanpa library tambahan:

```bash
# 1. Nilai dan urutkan opsi hook Reel
python3 skills/igs-reel/hookscore.py hooks.txt

# 2. Ubah skrip jadi beat sheet berwaktu (default 145 WPM Bahasa Indonesia)
python3 skills/igs-reel/beats.py script.txt --target 30

# 3. Periksa caption & lihat pratinjau 125 karakter pertama
python3 skills/igs-caption/caption.py caption.txt --keywords "desain kemasan,branding umkm"

# 4. Bersihkan jejak AI & klise IG Indonesia
python3 skills/igs-human/humanize.py draft.txt --report

# 5. Skor tingkat kealamian teks (bisa bandingkan sebelum vs sesudah)
python3 skills/igs-human/detect.py before.txt after.txt

# 6. Urutkan hasil riset manual berdasarkan kelipatan outlier
python3 skills/igs-viral/swipe.py captured.tsv --out ~/.instagram-id/swipe.md
```

---

## Batasan Jujur (Bukan Bot)

- **Tidak auto-posting, tidak auto-comment, tidak auto-DM, tidak scraping.** Otomatisasi semacam itu melanggar Ketentuan Penggunaan Instagram dan membuat akun terkena *action block* atau *restrict*. Semua skill berhenti di draf siap salin.
- **Tidak mengarang angka/fakta.** Jika data nyata belum kamu berikan, skill menulis `{{angka kamu}}` supaya kamu isi sendiri.
- **Batas hashtag Instagram adalah 5 per post** (berlaku sejak 18 Desember 2025). Linter caption otomatis menegakkan batas ini.

---

## Lisensi & Kredit

- Lisensi **MIT** ([LICENSE](LICENSE)).
- Karya asli: [instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) oleh Jake Schincariol ([opusjake.ai](https://opusjake.ai)).
- Adaptasi Indonesia (`igs-*`): dirancang ulang untuk bahasa, angka, dan budaya audiens Instagram Indonesia.
