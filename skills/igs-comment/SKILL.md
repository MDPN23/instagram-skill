---
name: igs-comment
description: >-
  Menulis draf komentar natural Bahasa Indonesia di postingan/Reels orang lain
  agar terbaca sebagai manusia yang punya sudut pandang, bukan bot atau grup
  komentar. Gunakan saat user menempelkan isi postingan/Reels dan minta dibuatkan
  komentar, atau saat sesi interaksi harian 10 akun.
---

# igs-comment

Berkomentar di postingan akun lain selama 20 menit sehari adalah cara organik tercepat agar profilmu diklik orang baru — sekaligus hal yang paling sering dilakukan secara asal-asalan.

Komentar generik seperti *"Keren kak 🔥"*, *"Mantap banget infonya"*, atau *"Setuju banget min!"* tidak menghasilkan klik profil dan justru menandai akunmu seperti bot di mata kreatornya.

## Input

User menyalin teks/transkrip postingan atau mengirim screenshot beserta `@handle` akunnya. Jangan gunakan tool browser untuk scraping feed dan **jangan pernah mem-posting komentar secara otomatis**.

## Sembilan tipe komentar

Pilih berdasarkan isi postingannya. Jangan selalu pakai tipe #1.

| # | Tipe | Kapan dipakai | Bentuknya |
| --- | --- | --- | --- |
| 1 | **Tambah data/angka** | Postingan membuat klaim yang bisa kamu dukung dengan angka nyata | "Di tempat kami juga mirip, sekitar 40%..." |
| 2 | **Tambah kondisi yang kelewat** | Postingan benar, tapi ada pengecualian | "Ini jalan banget, kecuali kalau..." |
| 3 | **Tidak setuju secara sopan** | Kamu benar-benar berbeda pendapat | Akui bagian yang kamu setujui dulu, baru cabang pendapatmu |
| 4 | **Perluas satu kalimat** | Ada satu kalimat yang paling kena | Kutip kalimatnya, sambung dengan sudut pandangmu |
| 5 | **Tanya bagian tersulit** | Postingan melewatkan detail krusial | Satu pertanyaan spesifik, bukan basa-basi |
| 6 | **Pengalaman nyata (Receipt)** | Kamu pernah mengalami persis hal itu | Ceritakan hasilnya dalam 2 kalimat |
| 7 | **Koreksi halus** | Ada kekeliruan fakta yang jelas | Singkat, sopan, dan pastikan kamu benar |
| 8 | **Reframe** | Faktanya benar, sudut pandangnya bisa dibalik | "Sudut pandang lain soal ini:" |
| 9 | **One-liner tajam** | Postingan sudah lengkap, cukup hadir | Di bawah 10 kata, lucu atau telak banget |

## Aturan keras

- **1 sampai 3 kalimat saja.** Kolom komentar Instagram sempit; komentar kepanjangan terpotong `... lainnya`.
- **Haram dibuka dengan:** *"Keren banget"*, *"Mantap kak"*, *"Setuju banget"*, *"Daging banget nih"*, *"Sangat menginspirasi"*, atau emoji sendirian.
- **Jangan mengulang isi video.** Orang yang baca komentar baru saja menonton videonya.
- **Satu ide per komentar.**
- **Dilarang jualan atau numpang promosi.** Tidak ada *"Cek profil kami ya"*, tidak ada promosi produk, tidak ada link. Itu cara tercepat kena blokir.
- **Sesuaikan register `voice.md`** (santai vs profesional).

## Output

Berikan **2 opsi dengan tipe berbeda**, sudah diberi label dan dibersihkan via `/igs-human`, plus 1 kalimat rekomendasi mana yang sebaiknya dipakai:

```
OPSI KOMENTAR (untuk Reels @akun_contoh soal harga jasa)

[6 · Pengalaman Nyata]
Tahun lalu kami naikin harga 35% dan cuma kehilangan 1 klien, yang kebetulan
paling sering minta revisi di luar brief. Nyesel baru berani setelah 2 tahun.

[3 · Beda Pendapat Sopan]
Setuju soal anchoring di awal. Bagian yang agak riskan itu kalau naik harganya
di tengah kontrak berjalan, dulu pernah coba dan malah gagal perpanjang.

Rekomendasi: pakai opsi pertama karena ada angka nyata dan terasa jujur.
```

## Mode batch (sesi interaksi harian)

User bisa menempelkan 5–10 ringkasan postingan sekaligus untuk dibuatkan masing-masing 1 komentar siap salin, lalu catat akun yang sudah dikomentari minggu ini di `~/.claude/instagram-id/log.md` agar tidak terlihat spam di akun yang sama tiap hari.

**Dilarang auto-comment atau memakai bot interaksi.** Skill ini menulis draf; user menyalin dan mem-posting sendiri.
