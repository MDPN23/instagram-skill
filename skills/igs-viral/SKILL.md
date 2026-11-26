---
name: igs-viral
description: >-
  Membantu riset Reels yang sedang bekerja di niche Instagram Indonesia secara
  manual terpandu (tanpa scraping/bot), mengurutkannya berdasarkan kelipatan
  outlier terhadap median akun masing-masing, menamai formula hook-nya, dan
  membuat swipe file siap pakai. Gunakan saat user bilang "cari konten viral",
  "apa yang lagi rame di niche gue", "bedah akun kompetitor", "bikin swipe file",
  atau "kenapa reel ini bisa rame".
---

# igs-viral

Skill riset. Skill lain menulis; skill ini membantu kamu membaca data nyata di niche-mu. Cukup jalankan sebulan sekali, bukan tiap hari.

Satu skrip Python di folder ini berjalan lokal:

```bash
python3 swipe.py captured.tsv --out ~/.claude/instagram-id/swipe.md
```

## Satu prinsip yang membuat riset ini berguna

**Views mentah bukan bukti.** Akun 2 juta follower yang dapat 400 ribu views itu hari biasa. Akun 4 ribu follower yang dapat 400 ribu views menemukan pola yang benar-benar layak dipelajari.

Karena itu, semua Reels diurutkan berdasarkan **kelipatan outlier**: `views / median views terbaru akun tersebut`. Di atas **3x** = sinyal kuat. Di bawah **1.5x** = hari normal, tidak perlu ditiru meski angkanya terlihat besar.

Pilih akun pembanding yang ukurannya **sekitar 1x sampai 10x** dari ukuran akunmu sekarang.

## Langkah 1: pilih 6–12 akun acuan

Minta user memilih atau setujui daftar akun:
- **4 akun langsung (direct):** niche sama, target audiens Indonesia sama, 1–2 langkah di depan.
- **4 akun bersebelahan (adjacent):** niche berbeda tapi target pembelinya sama (sumber terbaik meminjam format baru sebelum kompetitor pakai).
- **2–4 akun besar (outsized):** hanya untuk belajar struktur format, bukan meniru gaya bicara atau frekuensi posting.

Minta juga user membuka folder **Tersimpan (Saved)** di Instagram mereka sendiri — itu korpus tercepat yang sudah tersaring selera mereka.

## Langkah 2: kumpulkan data secara manual (bukan scraping)

**Aturan yang tidak bisa ditawar:**
- **Dilarang login ke Instagram atas nama user dan dilarang minta password.** User membuka Instagram di HP/browser mereka sendiri lalu mencatat atau menyalin datanya ke sini.
- **Ini membaca, bukan scraping.** 6–10 akun, masing-masing 10–12 Reels, dengan kecepatan manusia. Scraping otomatis melanggar Ketentuan Penggunaan Instagram dan bikin akun kena restrict/blokir.
- **Tiru polanya, bukan videonya.** Yang diambil adalah struktur hook, durasi, ritme potong, dan jenis CTA — bukan mencontek skrip atau suara kreator lain.

**Kolom yang dicatat per Reel (format TSV):**

| kolom | keterangan |
| --- | --- |
| `account` | handle `@akun` |
| `followers` | jumlah follower di profil |
| `median` | lihat 12 Reels terakhir akun itu, ambil angka tengahnya |
| `views` | jumlah views Reel ini |
| `hook` | kalimat pertama persis seperti diucapkan atau ditulis di layar |

**Alternatif sumber publik (YouTube Shorts Indonesia):** Jika sulit mencatat banyak data di Instagram, pola hook video pendek di YouTube Shorts hampir identik dan datanya publik tanpa login (bisa ambil judul/transkrip otomatis bahasa Indonesia `id.*`).

## Langkah 3: urutkan dengan `swipe.py`

Simpan catatan ke file TSV:

```
account	followers	median	views	hook
@contoh_umkm	48000	11000	412000	Jarang ada yang bilang kalau 30 Reels pertamamu wajar sepi
```

Jalankan:

```bash
python3 swipe.py captured.tsv --out ~/.claude/instagram-id/swipe.md
```

Skrip akan menghitung kelipatan outlier, mengklasifikasikan formula berdasarkan 26 formula `igs-reel/hooks.json`, menilai skor hook dengan `hookscore.py`, dan membandingkan sepertiga teratas vs terbawah.

## Langkah 4: baca maknanya dengan jujur

Laporkan 3 hal saja:
1. **Formula mana yang dominan di sepertiga teratas** (dengan jumlah kemunculan).
2. **Kesamaan struktur sepertiga teratas vs terbawah** (panjang kata hook, apakah ada angka, apakah langsung demo visual, jenis CTA).
3. **Baris `belum-terklasifikasi`.** Ini kolom paling berharga — baca manual karena sering ada pola hook lokal baru yang belum masuk `hooks.json`.

Sebutkan ukuran sampel dengan jujur: 30–40 Reels dari 6+ akun cukup untuk membaca pola; 10 Reels belum cukup untuk kesimpulan besar.

## Langkah 5: ubah jadi bahan syuting kamu sendiri

Untuk 3 formula teratas, tulis **versi milik user sendiri** (pakai cerita & angka dari `voice.md`, bukan menyalin topik kompetitor). Siapkan untuk langsung diteruskan ke `/igs-reel`.

Simpan hasil ke `~/.claude/instagram-id/swipe.md` agar otomatis dibaca oleh `/igs-reel` dan `/igs-plan`.

**Tidak ada aksi follow, like, scraping, atau posting otomatis di skill ini.**
