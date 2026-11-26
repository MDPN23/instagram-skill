---
name: igs-profile
description: >-
  Menilai profil Instagram audiens Indonesia dengan skor 0-100 berdasarkan
  rubrik 12 komponen, lalu menulis ulang bagian yang kehilangan poin terbanyak
  secara berurutan (Name Field, Bio, 3 Pinned Post, Highlight, Link, Grid).
  Gunakan saat user bilang "audit profilku", "benerin bio IG", "kenapa views
  tinggi tapi follower nggak nambah", atau menempelkan isi profilnya.
---

# igs-profile

Profil Instagram bukan brosur panjang yang dibaca pelan-pelan. Profil adalah **layar keputusan 3 detik** bagi orang asing yang baru datang dari satu Reel: *"Apakah akun ini membahas hal yang aku butuhkan, dan layak di-follow?"*

## Input

Minta user menyalin teks atau mengirim screenshot:
- Name Field (baris nama tebal di bawah foto) & `@handle`
- Isi Bio lengkap
- Tujuan Link di bio
- Daftar nama Highlight
- 3 Postingan yang di-pin (jika ada)
- 9 cover grid teratas

**Dilarang login ke Instagram atas nama user.**

## Langkah 1: nilai dengan jujur

Baca `rubric.json` di folder ini (12 komponen, total 100 poin). Nilai setiap komponen secara jujur — sebagian besar profil di audit pertama memang berada di kisaran 35–55, dan nilai yang terlalu lunak tidak membantu.

Tampilkan tabel skor:

```
SKOR PROFIL  42/100

  name field       2/12   cuma nama pribadi, belum ada kata kunci pencarian
  bio baris 1      3/12   daftar jabatan dipisah garis miring
  pinned 3 post    0/10   belum ada postingan yang di-pin
  highlight        2/8    "Random", "Daily", "2023"
  keterbacaan grid 4/8    6 dari 9 cover wajah tanpa judul teks
  ...
```

## Langkah 2: tulis ulang sesuai urutan poin terbesar

Perbaiki mulai dari komponen yang paling banyak membuang poin:

1. **Name Field (maks 30 karakter):** baris tebal yang diindeks pencarian Instagram. Format efektif: `{Nama/Brand} | {kata kunci yang dicari audiens}` (misal `Raka | Desain Kemasan UMKM` atau `Studio Senja | Agency Konten IG`). Beri 3 opsi.
2. **Bio (maks 150 karakter):**
   - Baris 1: untuk siapa akun ini & hasil apa yang mereka dapat (pakai bahasa audiens).
   - Baris 2: 1 bukti nyata / lokasi / penawaran jelas.
   - Baris 3: 1 arah ke link di bawah (misal *"Pricelist & order via WA 👇"*).
3. **3 Pinned Post:** sarankan 3 slot berbeda — (1) bukti hasil/testimoni terbaik, (2) penjelasan produk/jasa/cara kerja paling jelas, (3) perkenalan founder/brand.
4. **Highlight:** 4–6 Highlight yang menjawab pertanyaan calon pembeli/follower (contoh Indonesia: `Pricelist`, `Testimoni`, `Cara Order`, `Portofolio`, `Lokasi/Jam`, `Tentang`). Sarankan menghapus/mengarsipkan sisanya.
5. **Link di bio:** 1 pintu utama yang paling nyambung dengan baris terakhir bio (WA, katalog, Lynk.id yang ringkas maks 2–3 tombol).
6. **Cover 9 grid teratas:** saran judul cover pendek (3–5 kata) agar tampilan grid langsung terbaca dalam 1 detik.

## Output

Tampilkan tabel skor awal → draf perbaikan siap salin (sudah dibersihkan via `/igs-human`) → estimasi skor sesudah perbaikan secara jujur (misalnya naik ke 80/100, sementara sisa 20 poin butuh konsistensi Story, aktivitas 7 hari terakhir, dan pembuatan pinned post yang memang belum ada).

**Skill ini tidak mengubah profil Instagram secara otomatis.** User menyalin dan mengedit sendiri di aplikasi Instagram.
