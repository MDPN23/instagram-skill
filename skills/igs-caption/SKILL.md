---
name: igs-caption
description: >-
  Menulis dan memeriksa (lint) caption Instagram Bahasa Indonesia — fokus pada
  125 karakter pertama sebelum "... lainnya", isi, satu CTA, kata kunci SEO,
  dan maksimal 5 hashtag spesifik. Gunakan saat user minta "bikinin caption",
  "caption untuk reel ini", "cek captionku", atau tanya soal hashtag.
---

# igs-caption

Satu skrip Python di folder ini berjalan lokal:

```bash
python3 caption.py caption.txt
python3 caption.py caption.txt --keywords "desain kemasan,branding umkm"
```

Skrip menampilkan persis 125 karakter pertama yang terlihat di feed sebelum `... lainnya`. Baca kotak pratinjau itu dulu sebelum mengevaluasi sisa caption.

## Tentukan dulu tugas caption ini (Job A vs Job B)

Kesalahan paling umum adalah memperlakukan semua caption sama.

- **Job A — Video sudah punya hook kuat (Reels).** Hook sudah terjadi di 2 detik pertama video. Caption tidak perlu bersaing jadi hook kedua. Tugasnya: memperjelas CTA (misal kata kunci komentar), memberi konteks tambahan, dan menyelipkan kata kunci pencarian (SEO).
- **Job B — Caption adalah kontennya (Foto, Single Image, Carousel).** Baris pertama caption adalah hook-nya: konkret, pendek, dan berhenti di titik yang bikin orang mau klik `... lainnya`.

Sebutkan secara eksplisit kamu menulis Job A atau Job B beserta alasannya.

## Struktur caption

```
Baris 1     125 karakter yang langsung terlihat.
            Job A: CTA atau konteks inti secara lugas.
            Job B: hook konkret.
            Haram dibuka dengan salam, hashtag, atau emoji di karakter pertama.
Isi         2-6 paragraf pendek (1-2 kalimat per paragraf) dengan jarak spasi
            antar paragraf. Di sini kata kunci SEO ditanam secara natural.
CTA         SATU aksi saja: komen kata kunci, simpan, DM, atau link di bio.
Hashtag     Maksimal 5 hashtag spesifik di baris paling bawah (atau 0).
```

Batas keras Instagram adalah 2.200 karakter, tapi caption yang padat 400–800 karakter hampir selalu lebih banyak dibaca habis daripada esai 2.000 karakter.

## Fakta soal hashtag & SEO Instagram

- **Batas resmi Instagram sejak 18 Desember 2025 adalah maksimal 5 hashtag per post** (turun dari 30). Blok 20–30 hashtag di catatan HP sudah usang dan akan langsung ditolak (`FAIL`) oleh `caption.py`.
- Buang hashtag kosong seperti `#fypindo`, `#viral`, `#reelsindo`, `#explorepage` — tidak membantu algoritma memahami topikmu.
- **Kata kunci pencarian (SEO) jauh lebih penting:** Pencarian Instagram membaca kalimat alami di dalam caption. Tulis frasa yang benar-benar diketik orang Indonesia (misal *"jasa foto produk makanan Bandung"* atau *"template invoice freelancer"*) di dalam kalimat yang wajar.

## Aturan keras

- **Tidak ada URL di badan caption.** Caption Instagram tidak bisa diklik. Arahkan ke link di bio atau DM.
- **Satu CTA saja.** Minta like + komen + save + share sekaligus membuat penonton tidak melakukan satu pun.
- **Kata kunci komentar harus satu kata mudah diketik**, tanpa spasi dan tanpa emoji (contoh: `Komen KONTRAK` atau `Ketik KATALOG`).
- **Emoji secukupnya** sebagai penanda, bukan dekorasi (linter memberi peringatan jika > 4 emoji per 100 karakter).
- **Sertakan saran Alt Text** singkat untuk foto/carousel agar terbaca pencarian dan aksesibilitas.

## Alur kerja

1. Baca `voice.md` (atau profil klien agency).
2. Tentukan Job A atau Job B.
3. Tulis draf caption.
4. Bersihkan lewat `/igs-human`.
5. Jalankan `caption.py` dengan `--keywords` dari user. Perbaiki semua `FAIL` dan jelaskan semua `WARN` secara terbuka.
6. Tampilkan draf siap salin + ringkasan hasil lint:

```
CAPTION SIAP SALIN
tugas:      Job A - hook sudah di Reels
area feed:  114 / 125 karakter terpakai sebelum "... lainnya"
CTA:        satu, komen KONTRAK
hashtag:    3 tag spesifik
SEO:        "kontrak klien" (baris 2), "harga freelancer" (baris 4)
linter:     SIAP
```

**Skill ini tidak pernah mem-posting apa pun.** Kamu tinggal salin dan tempel saat upload.
