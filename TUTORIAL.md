# Tutorial Penggunaan Instagram Skill Indonesia (`igs-*`)

Panduan singkat dan praktis buat kamu yang baru pertama kali memakai paket `igs-*` — baik kamu seorang **kreator**, **pemilik bisnis/UMKM**, maupun **social media agency**.

Ingat prinsip utamanya: **skill ini asisten pribadi, bukan bot.** AI membantu riset, menyusun ide, menulis draf, dan mengecek kualitasnya; **kamu tetap pegang kendali penuh untuk review dan upload sendiri di Instagram.**

---

## Langkah 1: Pasang Skill (1 Perintah — Mendukung Semua AI)

Jalankan installer universal dari dalam folder repo `instagram-skill`:

```bash
chmod +x install.sh

# Pasang ke SEMUA platform sekaligus (Claude, Codex, Gemini, Kimi, Universal)
./install.sh --all

# Atau pilih platform yang kamu pakai saja:
./install.sh --codex               # OpenAI Codex CLI (~/.codex/skills/)
./install.sh --gemini              # Gemini CLI / Antigravity (~/.gemini/skills/)
./install.sh --kimi                # Kimi CLI (~/.kimi/skills/)
./install.sh --claude              # Claude Code (~/.claude/skills/)
./install.sh --agents              # Universal (~/.agents/skills/ — OpenCode, Cursor, Windsurf, dll.)
./install.sh --all --symlink       # Pakai symlink biar otomatis update saat git pull
```

Installer otomatis menyiapkan folder data universal `~/.instagram-id/` dan menyalin template `voice.md` tanpa menimpa file yang sudah ada.

### Pakai di Web Chat (ChatGPT, Gemini Web, Kimi Web, Claude Web, DeepSeek, dll.)
1. Buka salah satu file `skills/igs-<nama>/SKILL.md` (misal `skills/igs-reel/SKILL.md`).
2. Salin seluruh isinya + isi `voice.md` kamu, lalu tempel di awal chat baru.
3. Kirim ide kontenmu seperti biasa. (Untuk cek skor hook/caption/humanizer, kamu tetap bisa menjalankan 6 skrip Python di terminal lokal kapan saja).

---

## Langkah 2: Isi `voice.md` (5 Menit — Paling Penting!)

Buka `~/.instagram-id/voice.md` dan isi profilmu. File ini dibaca oleh semua AI (Codex, Gemini, Kimi, Claude, dll.) supaya hasilnya tidak terdengar kaku seperti robot.

**Cara paling cepat (tanpa ngetik dari nol):**
Ambil 3 caption atau transkrip Reels terbaik yang pernah kamu buat, tempel ke chat, lalu bilang:
> *"Tolong isi `~/.instagram-id/voice.md` saya berdasarkan 3 contoh ini. Panggilan saya pakai aku-kamu, target audiens UMKM kuliner, zona waktu WIB."*

### Tips Khusus Agency (Banyak Akun Klien)
Simpan profil suara tiap klien di folder terpisah:
- `~/.instagram-id/clients/kopi-senja.md`
- `~/.instagram-id/clients/klinik-kulit-aura.md`

Saat membuat konten, cukup tulis:
> `/igs-reel pakai profil klien kopi-senja: kenapa biji kopi robusta lokal sering diremehkan padahal margin kedainya lebih tinggi`

---

## Langkah 3: Alur Kerja Praktis (Dari Nol Sampai Siap Posting)

### A. Setup Awal (Sekali di Awal Bulan)
1. **Beresin profil dulu** agar penonton baru langsung mau follow:
   ```
   /igs-profile (tempel bio, name field, highlight, dan 3 pinned post kamu)
   ```
2. **Kumpulkan bahan riset niche** (manual dari 6–10 akun acuan atau folder *Saved*-mu):
   ```
   /igs-viral
   ```
   Hasilnya otomatis tersimpan di `~/.instagram-id/swipe.md` dan dipakai oleh skill lain.

### B. Rencana Mingguan (Tiap Minggu Sore / Senin Pagi)
```
/igs-plan minggu ini kita baru selesai proyek redesign kemasan 3 UMKM dan ada klien yang komplain soal revisi
```
Kamu akan mendapat jadwal 4–5 konten (WIB/WITA/WIT) + daftar 10 akun untuk interaksi harian.

### C. Produksi Satu Konten Reels (10 Menit)
1. **Buat skrip Reels:**
   ```
   /igs-reel cerita kita rugi Rp 15 juta gara-gara tidak tulis batas revisi di kontrak
   ```
   Skill akan otomatis memberi 3 opsi hook (sudah dinilai `hookscore.py`), skrip lisan, teks layar terpisah, dan beat sheet berwaktu (`beats.py`).
2. **Buat caption-nya:**
   ```
   /igs-caption buatkan caption untuk Reel di atas, CTA komen KONTRAK, keyword SEO: kontrak klien, freelance desain
   ```
   Skill otomatis mengecek 125 karakter pertama sebelum `... lainnya`, batas 5 hashtag, dan satu CTA.
3. **Humanisasi (biasanya sudah otomatis dijalankan, tapi bisa dipanggil manual kapan saja):**
   ```
   /igs-human (tempel drafmu kalau terasa masih kaku)
   ```
4. **Kamu syuting, edit, salin caption, dan upload sendiri di Instagram.**

### D. Rutinitas Harian (20 Menit Manual)
- **Sebelum posting:** buka 5–10 akun di daftar interaksi, tempel ringkasan postingannya ke `/igs-comment`, pilih komentar terbaik, lalu tempel manual di Instagram.
- **Di Story:** jalankan `/igs-story` untuk 3–5 frame harian yang alami dan memancing balasan DM.
- **1 jam setelah posting:** salin komentar yang masuk ke `/igs-reply` untuk dipilah dan dibalas cepat (plus menangkap pertanyaan yang bisa dijadikan Reel baru).
- **Kalau ada calon pembeli/klien DM:** pakai `/igs-dm` untuk menyusun balasan dan follow-up yang sopan.

### E. Evaluasi Akhir Bulan
Tempel data Insights atau screenshot 20–30 postingan terakhirmu ke:
```
/igs-audit
```
Kamu akan tahu persis konten mana yang benar-benar menarik non-follower & share, mana yang harus dihentikan, dan apakah masalah utamamu ada di **hook** atau di **profil**.

---

## Contekan Cepat: Mau Ngapain? Pakai Command Apa?

| Kebutuhanmu sekarang | Command |
| --- | --- |
| Punya 1 ide, mau bikin skrip video pendek | `/igs-reel` |
| Mau bikin konten slide edukasi / checklist | `/igs-carousel` |
| Sudah punya video/foto, bingung nulis caption & hashtag | `/igs-caption` |
| Bingung hari ini mau update Story apa | `/igs-story` |
| Tulisan terasa kaku / "bau ChatGPT" | `/igs-human` |
| Views lumayan tapi follower nggak nambah | `/igs-profile` |
| Bingung minggu ini mau posting apa aja | `/igs-plan` |
| Mau tahu pola hook apa yang lagi jalan di niche-mu | `/igs-viral` |
| Mau komentar di akun orang tapi bingung nulis apa | `/igs-comment` |
| Banyak komentar masuk di postingan sendiri | `/igs-reply` |
| Mau balas DM, kirim katalog, atau pitch kolaborasi | `/igs-dm` |
| Punya video YouTube / podcast / artikel panjang | `/igs-repurpose` |
| Mau evaluasi hasil konten sebulan terakhir | `/igs-audit` |

---

## Tips Agar Hasilnya Maksimal

1. **Selalu kasih 1 fakta nyata.** Semakin spesifik inputmu (ada angka Rupiah, durasi, kejadian nyata, atau kutipan klien), semakin tajam hasilnya.
2. **Jangan terima draf mentah tanpa baca keras.** Baca skrip Reel dengan suara keras sekali sebelum rekam — kalau ada kata yang tidak biasa kamu ucapkan, ubah lalu update `voice.md`.
3. **Edit `skills/igs-human/slop.json` kalau perlu.** Jika ada kata yang memang ciri khasmu tapi ikut terhapus humanizer, hapus kata itu dari `slop.json`.
