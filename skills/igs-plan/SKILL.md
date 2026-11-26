---
name: igs-plan
description: >-
  Menyusun rencana konten mingguan Instagram untuk audiens Indonesia — jadwal
  posting (WIB/WITA/WIT), format konten, sudut pandang konkret, formula hook,
  dan daftar 10 akun interaksi harian. Gunakan saat user bilang "rencana konten
  minggu ini", "jadwal posting", "bingung mau posting apa", atau "content calendar".
---

# igs-plan

Ruang kendali mingguan. Skill lain mengeksekusi; skill ini menentukan apa yang layak dieksekusi minggu ini. Jalankan sekali seminggu di hari yang sama.

## Input

Baca `~/.claude/instagram-id/voice.md` (atau profil klien agency), `swipe.md`, dan `log.md` jika sudah ada.
- `swipe.md` (dari `/igs-viral`) menentukan formula hook yang terbukti jalan di niche user.
- `log.md` mencegah pengulangan topik dari 2 minggu terakhir.

Jika belum ada, tanyakan 4 hal dalam satu pesan:
1. Apa yang dijual/ditawarkan, dan siapa target audiens spesifiknya?
2. 3–4 pilar topik utama yang ingin dibangun.
3. Kejadian nyata minggu ini: pertanyaan klien/pembeli, angka penjualan, kesalahan kerja, proyek baru, atau perdebatan di industri. (Ide terbaik datang dari kejadian nyata, bukan teori).
4. 10 akun yang relevan untuk interaksi harian.

## Komposisi postingan mingguan

Target realistis: **4–5 postingan per minggu**, minimal 3 di antaranya **Reels** (karena Reels adalah format utama yang menjangkau non-follower). Carousel dipakai untuk memperdalam kepercayaan follower, sementara Story berjalan harian.

Campur jenis kontennya — jangan dua jenis yang sama berturut-turut:

| Jenis | Porsi | Tugas utamanya |
| --- | --- | --- |
| **Bukti (Proof)** | 1× / minggu | Kejadian nyata dengan angka/hasil (studi kasus, testimoni, proses). Reels. |
| **Edukasi (Teach)** | 1–2× / minggu | Satu hal praktis yang bisa langsung dipraktikkan hari ini. Reels atau Carousel. |
| **Opini (Opinion)** | 1× / minggu | Sudut pandang tegas yang memicu diskusi sehat. Reels. |
| **Cerita (Story)** | 1× / 2 minggu | Cerita nyata yang punya biaya/pelajaran. Reels. |
| **Penawaran (Offer)** | 1× / 2 minggu | Jualan jujur, jelas, tanpa bertele-tele. Carousel atau Story. |

Untuk setiap slot wajib sebutkan: **pilar, sudut pandang spesifik (bukan topik abstrak), format, dan nomor formula hook dari `igs-reel/hooks.json`**.
Contoh: *"Tips marketing"* bukan rencana. *"Kenapa promo diskon 30% di kedai kopi malah bikin boncos — pakai formula #1"* itu baru rencana.

## Jam posting (WIB / WITA / WIT)

Sesuaikan dengan zona waktu audiens utama (bukan selalu zona waktu pembuat):
- **Audiens umum / konsumen / UMKM:** jam istirahat siang (11.30–13.00) atau pulang kerja / santai malam (18.30–20.30 waktu lokal audiens).
- **Audiens B2B / profesional / agency:** pagi sebelum kerja (07.30–09.00) atau jam istirahat siang.

Tetapi katakan jujur: **jam posting jauh kalah penting dibanding 2 detik pertama.** Jangan habiskan waktu mengutak-atik jam kalau hook-nya masih lemah.

## Sesi interaksi harian (20 menit manual, bukan bot)

Susun daftar 10 akun untuk dikomentari secara manual sebelum posting:
- **5 akun jangkauan (reach):** akun lebih besar dengan audiens yang kamu incar (komentar di jam pertama).
- **3 akun sejawat (peers):** ukuran & bidang setara yang biasa saling dukung.
- **2 akun calon pembeli/klien (buyers):** bangun kehadiran beberapa minggu dulu, dilarang hard-selling di kolom komentar.

Arahkan draf komentarnya ke `/igs-comment`.

## Output

```
RENCANA MINGGUAN · 15–21 SEP (WIB)

SEN  Interaksi saja (20 menit manual, daftar di bawah)
SEL  19.00 WIB  REEL      BUKTI    #5  Pangkas Waktu     - proposal 5 jam jadi 20 menit
RAB  Story harian + interaksi
KAM  12.00 WIB  CAROUSEL  EDUKASI  Caption Job B         - 4 pasal wajib di kontrak klien
JUM  19.30 WIB  REEL      OPINI    #2  Perintah Larangan - stop kasih revisi tanpa batas
SAB  -
MIN  18.30 WIB  REEL      CERITA   #21 Tengah Kalimat    - klien minta refund setelah ACC

STORY    Harian 3–5 frame, pasang Question Box di hari Kamis.
INTERAKSI (5 reach / 3 peers / 2 buyers): ...

Ketik "tulis Selasa" kalau mau langsung dibuatkan skripnya.
```

Simpan rencana ke `~/.claude/instagram-id/plan.md`. **Tidak ada penjadwalan atau posting otomatis ke Instagram.**
