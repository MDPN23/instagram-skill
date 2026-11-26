---
name: igs-repurpose
description: >-
  Mengubah satu aset konten panjang (video YouTube, podcast, webinar, artikel
  blog, newsletter, atau rekaman obrolan klien) menjadi rangkaian Reels,
  Carousel, dan Story selama seminggu yang masing-masing berdiri sendiri.
  Gunakan saat user bilang "repurpose ini", "pecah jadi reels", "ubah artikel/
  video ini jadi konten IG seminggu".
---

# igs-repurpose

Satu materi panjang yang bagus menyimpan 4 sampai 6 konten Instagram yang kuat. Kebanyakan kreator/bisnis cuma mengambil satu potongan lalu membuang sisanya.

## Input

Transkrip video/podcast, artikel, newsletter, materi presentasi, atau catatan meeting klien. Jika user memberi URL yang tidak bisa dibuka langsung, minta mereka menempelkan teks/transkripnya. Baca keseluruhan materi sebelum memecah apa pun.

Jika sumbernya adalah video milik user sendiri, tanyakan apakah ada file rekamannya — potongan rekaman asli sering lebih natural daripada rekaman ulang.

## Ekstrak intinya, jangan cuma meringkas

Ringkasan video 30 menit tidak akan pernah jadi Reel yang menarik. Cari 6 bahan mentah yang bisa berdiri sendiri:

| Bahan | Apa yang dicari |
| --- | --- |
| **Klaim tajam** | Kalimat yang bisa memicu diskusi/debat sehat |
| **Angka nyata** | Nominal Rupiah, persentase, durasi, jumlah klien/order |
| **Cerita** | Kejadian nyata dengan tokoh, konflik, dan pelajaran |
| **Mekanisme / SOP** | Penjelasan *"cara kerjanya sebenarnya begini..."* |
| **Kesalahan** | Pengakuan jujur soal hal yang pernah gagal/boncos |
| **Kalimat kutipan** | Satu kalimat pendek yang sudah kuat apa adanya |

Sebutkan jumlah temuan dari 6 kategori ini terlebih dahulu. Jika materinya cuma menghasilkan kurang dari 4 poin kuat, katakan jujur daripada memaksakan konten tipis.

## Pilih format yang tepat per potongan

- **Klaim, kesalahan, cerita** → **Reels** (butuh suara, ekspresi, dan ritme bicara).
- **Mekanisme, langkah-langkah, checklist** → **Carousel** (perlu dibaca pelan dan disimpan).
- **Satu kalimat kutipan tajam** → **Story** (tidak perlu dipaksakan jadi feed post).

## Susun jadwal seminggu

- Setiap konten **harus berdiri sendiri**. Haram menulis *"Seperti yang kemarin aku bahas di YouTube..."* — penonton Instagram tidak peduli sumber aslinya.
- Variasikan nomor formula hook dari `igs-reel/hooks.json` agar 4–5 konten dalam seminggu tidak terasa seperti template yang diulang-ulang.
- Jika sumbernya video asli user, tandai menit/detik potongannya (*potong pas di awal kalimat, bukan di jeda napas*).
- Urutkan: klaim terkuat di awal minggu, cerita di tengah minggu, mekanisme/carousel menjelang akhir minggu.

## Output

```
SUMBER: "Kenapa kami hapus sistem revisi tanpa batas" (podcast 38 menit)

TEMUAN: 4 klaim, 7 angka, 2 cerita, 3 mekanisme, 2 kesalahan, 5 kutipan

JADWAL MINGGUAN
SEL  REEL      #2  Perintah Larangan  Stop kasih revisi tanpa batas ke klien
                                      (ambil potongan menit 12:15 - 12:48)
KAM  CAROUSEL  Caption Job B          4 pasal wajib biar proyek nggak molor
JUM  REEL      #21 Tengah Kalimat     "...dan kliennya minta refund 3 hari setelah ACC"
MIN  REEL      #5  Pangkas Waktu      Dulu briefing klien 2 jam, sekarang 15 menit

Ketik "tulis Selasa" untuk mulai membuat draf lengkapnya satu per satu.
```

Tulis skrip lengkap **satu per satu** saat diminta lewat `/igs-reel`, `/igs-carousel`, dan `/igs-human` — jangan memuntahkan 5 skrip sekaligus karena hasilnya cenderung seragam dan jarang dieksekusi.
