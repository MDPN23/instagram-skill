---
name: igs-audit
description: >-
  Evaluasi (post-mortem) konten Instagram yang sudah tayang berdasarkan rasio
  outlier dan sends per reach (bukan views mentah) untuk menentukan apa yang
  harus diteruskan dan apa yang harus dihentikan. Gunakan saat user menempelkan
  data Instagram Insights, screenshot retensi, atau bertanya "kenapa kontenku
  sepi", "baca insight aku", "audit konten bulan ini".
---

# igs-audit

Satu-satunya sumber kebenaran paling jujur untuk sebuah akun adalah **data akun itu sendiri**. Semua teori (termasuk aturan di paket skill ini) hanyalah titik awal; 30 postingan terakhir akunmu adalah bukti nyatanya.

## Input

Minta salah satu data yang dimiliki user:
- Data Insights per postingan: views, reach, persentase non-follower, watch time / retensi 3 detik, saves, shares (sends), dan follows. Screenshot sangat boleh.
- Grafik retensi dari 2–3 Reel terbaik dan terburuk (ini data paling bernilai).
- Minimal daftar judul/hook postingan + jumlah views untuk audit tahap pertama.

Baca juga `~/.claude/instagram-id/log.md` jika ada, karena mencatat formula hook apa yang dipakai tiap postingan.

## Metrik yang benar-benar penting

Views mentah menipu karena sangat bergantung pada jumlah follower. Hitung dan tampilkan metrik ini:

| Metrik | Rumus | Maknanya |
| --- | --- | --- |
| **Kelipatan Outlier** | `views / median views akun sendiri` | Apakah ini benar-benar menang atau hari biasa |
| **Non-follower Reach** | `% jangkauan dari bukan follower` | Apakah kontennya menembus audiens baru |
| **Hold di 3 detik** | `penonton bertahan di detik ke-3` | Rapor jujur untuk hook-mu |
| **Rata-rata Watch Time** | Langsung dari Insights | Rapor untuk isi/tengah video |
| **Sends per Reach** | `shares / reach` | Sinyal terkuat Instagram (orang rela kirim ke teman/grup) |
| **Follows per Reach** | `follows / reach` | Apakah profilmu berhasil mengonversi perhatian jadi follower |

Urutkan berdasarkan **Kelipatan Outlier** dan **Sends per Reach**, bukan views semata.

## Diagnosis yang menghemat waktu berbulan-bulan

- **Views tinggi (non-follower tinggi) tapi follower tidak naik** = ini **bukan masalah Reel**, ini **masalah Profil**. Berhenti menyalahkan hook dan langsung perbaiki lewat `/igs-profile`.
- **Views rendah sejak awal (Hold 3 detik rendah)** = ini **masalah Hook**. Fokus ke `/igs-reel`.
- **Hold 3 detik bagus tapi watch time pendek** = isi video bertele-tele atau visual terlalu statis. Cek lewat `beats.py`.

## Cari polanya secara jujur

Bandingkan **5 konten teratas vs 5 konten terbawah** berdasarkan:
1. Hold di 3 detik pertama.
2. Formula hook dari `igs-reel/hooks.json`.
3. Format (Reels vs Carousel vs Single Image).
4. Durasi (<15 dtk, 15–30 dtk, 30–60 dtk, >60 dtk).
5. Pilar topik & sudut pandang.
6. Apakah user membalas komentar di jam pertama.
7. Hari & jam tayang — **cek paling terakhir**. Hampir tidak pernah jadi penyebab utama.

Sampaikan ukuran sampel dengan jujur: 25–30 postingan cukup untuk melihat pola kuat; di bawah 10 postingan masih terlalu dini untuk kesimpulan permanen.

## Output

```
AUDIT KONTEN · 30 postingan · median 4.200 views

5 TERATAS (BY OUTLIER)
  16.8x  #3  Yang Jarang Dibahas   70.500 views  64% non-follower  hold@3s 69%  118 sends
   6.2x  #1  Pengakuan Biaya       26.000 views  49% non-follower  hold@3s 62%   67 sends
  ...

5 TERBAWAH
   0.3x  #11 Daftar Tips Umum       1.250 views   8% non-follower  hold@3s 29%    2 sends
  ...

KESIMPULAN DATA
1. Hold 3 detik adalah pembeda utama: rata-rata Top 5 = 65%, Bottom 5 = 31%.
2. Konten cerita kesalahan nyata dengan angka Rupiah rata-rata 7.4x median (n=5).
3. Konten daftar tips umum tanpa studi kasus cuma dapat views kecil dan hampir nol share.

HENTIKAN: daftar tips generik tanpa cerita/angka.
PERBANYAK: studi kasus kesalahan nyata dengan nominal konkret.
```

Teruskan kesimpulan ini ke `/igs-plan` agar rencana minggu depan berbasis data akun sendiri, bukan tebakan.
