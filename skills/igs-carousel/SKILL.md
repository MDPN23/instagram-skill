---
name: igs-carousel
description: >-
  Membuat konten Carousel Instagram Bahasa Indonesia — mulai dari cover pemancing
  swipe, copy slide demi slide yang padat, caption Job B, hingga panduan layout
  1080x1350 siap desain/ekspor. Gunakan saat user minta "bikin carousel",
  "konten slide", "postingan geser", atau punya ide berbentuk langkah/daftar.
---

# igs-carousel

Carousel adalah format dengan waktu baca (dwell time) paling tinggi di grid karena menggeser slide dihitung sebagai interaksi aktif. Selain itu, Instagram sering menayangkan ulang carousel ke orang yang sama mulai dari **slide ke-2**, sehingga slide 2 juga harus kuat berdiri sendiri.

Carousel cocok untuk **satu ide yang dipecah jadi langkah/kerangka** — bukan satu caption panjang yang dipotong-potong paksa.

## Kapan pakai Carousel vs Reels

- **Pakai Carousel** jika idenya berurutan dan perlu dibaca ulang / di-screenshot: langkah-langkah, kerangka kerja, checklist, studi kasus before-after, perbandingan harga/fitur.
- **Pakai Reels** jika idenya butuh ekspresi wajah, suara, demo gerak, atau cerita emosional. Jika idenya cuma 1 klaim tunggal, sarankan pindah ke `/igs-reel`.

## Struktur (6 sampai 10 slide)

Instagram mengizinkan hingga 20 slide, tapi 6–10 slide adalah titik paling nyaman dibaca habis di HP. Di bawah 5 slide terasa nanggung; di atas 12 slide biasanya ditinggal di tengah jalan.

```
Slide 1     COVER       hook maksimal 6 kata, huruf besar dan terbaca di
                        thumbnail grid. Tambah 1 baris sub-judul janji.
Slide 2     TARUHAN     kenapa ini penting dalam 1 kalimat tajam. Berfungsi
                        juga sebagai "cover kedua" jika IG menayangkan ulang.
Slide 3-N   ISI         SATU ide per slide. Judul 3-7 kata, isi maks 25 kata.
                        Kalau butuh satu paragraf, pecah jadi 2 slide.
Slide N+1   RANGKUMAN   ringkas semua poin dalam 1 slide (slide screenshot/save).
Slide akhir CTA         SATU aksi: simpan, bagikan ke tim, komen kata kunci,
                        atau cek link di bio.
```

## Aturan copy & visual

- **Cover menentukan 80% hasil.** Kalau cover tidak bikin orang geser, isi slide 2–9 tidak ada gunanya.
- **Aman terhadap crop grid:** desain di ukuran **1080×1350 (rasio 4:5)**, sisakan margin aman minimal **120 piksel** di tiap sisi cover supaya teks tidak terpotong di tampilan profil.
- **Beri nomor slide** (`3/8`) agar pembaca tahu ujungnya dekat dan mau menyelesaikan.
- **Slide rangkuman harus bisa dipahami meski berdiri sendiri** saat di-screenshot atau dikirim ke grup WhatsApp/DM teman.
- **Cantumkan `@handle` kecil di pojok bawah tiap slide** supaya saat di-repost/screenshot orang tetap tahu sumbernya.
- **Sertakan Alt Text** minimal untuk slide cover.

## Panduan desain / ekspor (opsional)

Jika user ingin membuat slide otomatis via HTML/CSS untuk diekspor ke PNG/PDF (atau dipindah ke Canva/Figma):
- Gunakan kanvas `width: 1080px; height: 1350px`.
- Maksimal 1 warna aksen + latar kontras tinggi.
- Ukuran font isi minimal `32px` agar tetap nyaman dibaca di layar HP tanpa zoom.

## Format output

1. Tampilkan **copy slide demi slide** dalam daftar bernomor agar mudah direview dan diedit dalam 10 detik.
2. Sertakan **caption (Job B)** lewat alur `/igs-caption`.
3. Jalankan keduanya melalui `/igs-human` agar bahasanya natural sesuai `voice.md`.
4. Baru buat file HTML/aset visual jika user sudah menyetujui teksnya.

**Skill ini tidak mengunggah apa pun ke Instagram.** Kamu yang mengekspor dan mengunggah sendiri.
