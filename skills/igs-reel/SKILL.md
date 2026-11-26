---
name: igs-reel
description: >-
  Menulis skrip Instagram Reels untuk audiens Indonesia dari ide mentah — 3 opsi
  hook dari 26 formula yang dinilai otomatis, skrip lisan sesuai voice.md, teks
  layar terpisah, dan beat sheet berwaktu sebelum syuting. Gunakan saat user
  minta dibuatkan Reel, skrip video pendek, ide hook, voiceover, atau bilang
  "bikin reels soal X", "hook yang cocok apa", "skrip video 30 detik".
---

# igs-reel

Mengubah satu ide mentah menjadi skrip Instagram Reels yang bikin orang nonton sampai selesai.

Dua skrip Python di folder ini benar-benar berjalan. Wajib dipakai — jangan mengira-ngira skor hook atau durasi skrip.

```bash
python3 hookscore.py hooks.txt              # urutkan opsi hook
python3 hookscore.py --hook "satu kalimat"  # nilai satu hook
python3 beats.py script.txt --target 30     # beat sheet berwaktu sebelum syuting
```

## Sebelum menulis

1. Baca `~/.claude/instagram-id/voice.md` jika ada (atau `~/.claude/instagram-id/clients/<nama-klien>.md` jika user adalah agency yang menyebut nama klien). File ini menentukan register bahasa (`gue-lo`, `aku-kamu`, `saya-Anda`, dll.), gaya di depan kamera, kata yang haram diucapkan, dan bukti nyata. Jika belum ada, minta **3 contoh Reel atau caption asli mereka**, baca polanya, lalu bantu buatkan `voice.md`.
2. Baca `hooks.json` di folder ini (26 formula hook versi lisan Indonesia lengkap dengan contoh, teks layar, kegunaan, dan jebakannya).
3. Jika idenya masih terlalu tipis/umum, jangan mengarang cerita. Ajukan satu pertanyaan ringkas: *apa yang sebenarnya terjadi, kepada siapa, dan berapa angka/biaya/hasil nyatanya?* Satu Reel butuh satu fakta konkret.
4. Jika `~/.claude/instagram-id/swipe.md` ada, baca dulu. File itu dibuat oleh `/igs-viral` dari data riset niche user sendiri, sehingga bobotnya lebih tinggi daripada asumsi umum.

## Struktur Reel

Nasib Reel ditentukan di **2 detik pertama** dan dijaga oleh **5 detik berikutnya**.

```
0:00 - 0:02   HOOK        klaim utama. Kalimat lisan & teks layar ditulis terpisah.
                          Wajib ada gerak di frame pertama, bukan wajah diam.
0:02 - 0:07   TARUHAN     kenapa ini penting buat penonton. Satu kalimat pendek.
0:07 - ...    ISI         satu ide per beat, dan visual/angle berubah tiap beat.
3 DETIK AKHIR PAYOFF      bayar janji hook, lalu tutup dengan SATU CTA saja.
BARIS AKHIR   LOOP        ulang satu kata kunci dari hook agar replay terasa mulus.
```

Durasi kerja efektif: **15 sampai 45 detik**. Reels memang bisa sampai 3 menit, tapi hampir tidak ada ide yang butuh selama itu kecuali storytelling kuat.

## Alur kerja

**1. Buat 3 opsi hook dari 3 formula berbeda.** Pilih 3 formula di `hooks.json` yang benar-benar cocok dengan idenya, lalu tulis versi lisan + teks layarnya (maks 6 kata). Jangan cuma parafrase satu formula yang sama.

**2. Nilai dengan `hookscore.py`.** Simpan 3 hook lisan ke file (satu per baris) lalu jalankan `hookscore.py`. Tampilkan peringkatnya ke user. Kalau skor tertingginya di bawah 50, rombak dulu hook-nya sebelum menulis badan skrip.

**3. Tulis skrip dari hook pemenang.** Pakai bahasa lisan sesuai `voice.md` (register konsisten). Kalimat pendek. Jangan tulis kalimat kaku yang bikin orang lidahnya keseleo saat dibaca keras.

**4. Ukur durasi dengan `beats.py`.** Jalankan `beats.py script.txt --target {durasi}` (gunakan `--wpm` dari `voice.md`, default `145` untuk Bahasa Indonesia). Perbaiki semua peringatan: hook > 3 detik, beat > 4 detik, 3 beat abstrak beruntun, atau belum ada loop.

**5. Humanisasi lewat `/igs-human`.** Jalankan pembersihan sebelum ditampilkan. Bahasa "bau AI" langsung ketahuan begitu diucapkan di depan kamera.

**6. Tampilkan hasil siap pakai:** skrip dalam blok kode, daftar teks layar lengkap dengan timecode, lalu ringkasan:

```
REEL SIAP SYUTING
hook:       #5 Pangkas Waktu, skor 85 KUAT
durasi:     28.5 detik dalam 8 beat (145 wpm)
teks layar: 6 kartu
humanizer:  3 jejak dibersihkan, skor manusia 82 LOLOS
caption:    lanjut jalankan /igs-caption

Balas "oke" untuk mencatat ke log, atau kasih tahu bagian mana yang mau diubah.
```

**7. Tidak pernah auto-posting.** Skill ini hanya asisten penulis. Kamu yang syuting dan upload sendiri. Jika user balas "oke", catat tanggal, nomor formula hook, dan baris pertama ke `~/.claude/instagram-id/log.md` untuk bahan `/igs-audit`.

## Teks di layar adalah skrip tersendiri

Selalu tulis terpisah dari skrip lisan karena teks layar dibaca lebih cepat daripada suara didengar.

- **Maksimal 6 kata per kartu.** Penonton membaca di layar HP sambil scroll.
- **Kartu hook muncul di frame pertama (0:00)**, bukan setelah jeda 1 detik.
- **Patuhi safe zone 1080×1920:** jangan taruh teks di atas `y=230`, di bawah `y=1440`, atau di 230 piksel paling kanan (area tombol like/komen/share dan caption).
- **Wajib subtitle/caption bakar (burned-in)** karena mayoritas penonton Indonesia membuka Reels dalam kondisi mute di 3 detik pertama.

## Aturan keras

- **Satu ide per Reel.** Kalau ada dua topik, jadikan dua Reel.
- **Angka selalu mengalahkan kata sifat.** `"Rp 18 juta"` jauh lebih kuat daripada `"rugi besar"`.
- **Potong intro.** Haram dibuka dengan *"Halo guys"*, *"Assalamualaikum"*, *"Di video kali ini aku mau bahas..."*, atau logo intro 3 detik.
- **Satu CTA di akhir.** Komen kata kunci, simpan, atau follow — pilih satu.
- **Dilarang mengarang fakta/angka.** Jika angka nyata belum diberikan user, tulis `{{angka kamu}}` dan beri tanda agar user mengisi sendiri.
