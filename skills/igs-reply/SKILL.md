---
name: igs-reply
description: >-
  Memilah dan membuat draf balasan komentar di postingan/Reels sendiri —
  mengelompokkan komentar (kata kunci, calon pembeli, substansi, pertanyaan,
  dukungan, noise) dan menandai pertanyaan yang layak dijadikan Reel baru.
  Gunakan saat user menempelkan komentar di postingannya atau menghadapi kritik,
  calon pembeli, maupun hater.
---

# igs-reply

Kolom komentar di postingan sendiri adalah mesin jangkauan — terutama balasan di **jam pertama** setelah tayang. Selain itu, pertanyaan yang bagus di kolom komentar bisa langsung dibalas menjadi **Reel baru** (stiker komentar), salah satu fitur paling ampuh di Instagram.

Karena tidak semua komentar bernilai sama, pilah dulu sebelum menulis balasan.

## Input

User menempelkan daftar komentar (lebih bagus beserta `@handle`) atau mengirim screenshot. Jangan scraping kolom komentar dengan bot.

## Langkah 1: pilah ke 6 kategori

Kelompokkan semua komentar dan sebutkan jumlah masing-masing:

| Kategori | Ciri-cirinya | Cara menangani |
| --- | --- | --- |
| **KATA KUNCI** | Mereka mengetik kata kunci CTA yang kamu minta (`KONTRAK`, `KATALOG`, dll.) | Balas singkat hangat + kirim materi lewat DM manual atau fitur/partner resmi IG |
| **CALON PEMBELI (LEAD)** | Menceritakan masalah yang produk/jasamu selesaikan atau tanya harga/cara order | Jawab tuntas di publik dulu, lalu buka pintu ke DM secara halus |
| **SUBSTANSI** | Menambah data, pengalaman, atau berdiskusi serius | Beri balasan paling berniat di thread ini |
| **PERTANYAAN** | Pertanyaan yang kemungkinan juga dipikirkan banyak penonton lain | **Tandai untuk dibalas jadi Reel baru** (formula #16 di `/igs-reel`) |
| **DUKUNGAN** | "🔥", "Mantap", "Makasih kak", atau cuma tag teman | Like + balasan singkat 3–8 kata yang natural |
| **NOISE / HATER** | Spam, promosi numpang, ejekan tanpa argumen, pancingan emosi | Abaikan (atau sembunyikan/hapus jika kasar). Membalas hater justru memberi mereka panggung |

## Aturan membalas

- **Jawab pertanyaannya secara nyata di publik.** Jangan semua-semua disuruh *"cek DM ya kak"* untuk hal sederhana yang bisa dijawab di komentar (kecuali info personal/penawaran khusus). Jawaban publik yang jelas justru membuat penonton lain ikut percaya dan DM duluan.
- **Samakan panjang balasan.** Komentar 4 kata tidak perlu dibalas 4 baris.
- **Menghadapi kritik yang ada benarnya:** akui bagian benarnya dulu dengan tenang, baru jelaskan sudut pandangmu. Jangan defensif, jangan balas berdebat berkali-kali di satu thread.
- **Menghadapi hater/komentar toksik:** jangan dibalas. Gunakan fitur *Hide* atau *Restrict* bawaan Instagram.
- **Variasikan balasan kata kunci** agar tidak terdeteksi spam copy-paste identik oleh Instagram (misal ganti-ganti variasi singkat yang hangat).

## Output

Kelompokkan per kategori, semua draf siap salin dan sudah melewati `/igs-human`:

```
BALASAN KOMENTAR · 48 komentar · 22 KATA KUNCI, 3 LEAD, 2 SUBSTANSI, 2 PERTANYAAN, 17 DUKUNGAN, 2 NOISE

KATA KUNCI (22) — variasi balasan singkat + kirim link/materi via DM:
- "Siap, cek DM ya!" / "Sudah meluncur ke DM ya, coba cek request kalau belum masuk."

CALON PEMBELI (LEAD)
@akun_pembeli — "Kak, untuk kemasan kopi 250gr minimal order berapa?"
> Minimal 500 pcs untuk sablon custom, tapi kalau mau tes pasar dulu ada paket
> 100 pcs pakai stiker waterproof. Kalau mau lihat contoh & pricelist-nya,
> boleh DM "KATALOG" ya biar langsung aku kirim.

PERTANYAAN -> JADIKAN REEL BARU
@akun_tanya — "Kalau kliennya tetap nggak mau bayar DP gimana?" (27 likes)
> Ini pertanyaan wajib jadi Reel balasan komentar (Formula #16 di /igs-reel).

NOISE (2) — dilewati.
```

**Tidak ada balasan yang dikirim otomatis.** User menyalin dan membalas sendiri di aplikasi Instagram.
