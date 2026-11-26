---
name: igs-human
description: >-
  Membersihkan jejak teks buatan mesin (em dash, karakter tak terlihat, kosakata
  "bau AI" & klise IG Indonesia) dari draf apa pun, lalu menilainya dengan panel
  5 pengecekan lokal sebelum ditampilkan ke user. Gunakan setiap kali teks perlu
  terdengar manusiawi, saat user bilang "humanize", "kok kaku/kayak AI banget",
  "bikin lebih natural", atau sebelum menampilkan skrip, caption, komentar,
  balasan, atau DM.
---

# igs-human

Dua skrip Python di folder ini berjalan langsung di mesinmu. Wajib dipakai — jangan cuma dilihat sekilas.

```bash
python3 humanize.py draft.txt --report        # bersihkan, tampilkan laporan perubahan
python3 detect.py draft.txt                   # nilai pada 5 indikator
python3 detect.py before.txt after.txt        # bandingkan skor sebelum & sesudah
```

Keduanya membaca `slop.json` versi Bahasa Indonesia: 18 kelas karakter tak terlihat, 11 penggantian tipografi, kamus kosakata "bau AI" & klise IG Indonesia, serta 15 pola struktural. File `slop.json` bebas diedit sesuai gaya bahasa di `voice.md`.

## Apa yang dibersihkan otomatis

1. **Karakter tak terlihat:** zero-width space/joiner, word joiner, soft hyphen, BOM, tag Unicode, non-breaking space. Keyboard HP tidak pernah menghasilkan karakter ini, tapi sering ikut terbawa saat copy-paste.
2. **Tipografi mesin:** em dash (`—`) jadi koma, en dash (`–`) jadi strip, kutip melengkung jadi kutip lurus, elipsis (`…`) jadi `...`, bullet (`•`) jadi `-`.
3. **Kosakata "bau AI" & klise IG Indonesia:** mengganti istilah kaku (*krusial, lanskap, optimalisasi, di era digital saat ini, mari kita simak, jangan di-skip, halo guys, semoga bermanfaat, jangan lupa like komen share*) menjadi bahasa lisan yang wajar sambil menjaga URL tetap utuh.

## Apa yang TIDAK diubah otomatis (tugasmu menulis ulang)

Pola kalimat tertentu hanya **ditandai** karena mengubah struktur kalimat butuh rasa bahasa:
- *"Bukan sekadar X, tapi Y"* dan *"Tidak hanya X, tetapi juga Y"*
- *"Ini bukan soal X. Ini soal Y."*
- Pertanyaan retoris satu kata (*"Hasilnya?"*, *"Alasannya?"*)
- Pola tiga serangkai (rule-of-three)
- Pengantar video (*"Di video kali ini aku mau bahas..."*)
- Daftar poin memakai emoji
- Tumpukan hashtag (> 5)
- CTA borongan (*"Jangan lupa like, komen, share, dan follow"*)

Tulis ulang baris-baris yang ditandai itu secara manual dengan tetap mempertahankan maknanya, lalu jalankan ulang `detect.py`.

## Panel 5 pengecekan (`detect.py`)

Skor 0–100 (makin tinggi makin terasa manusia):
- **BURSTINESS:** variasi panjang kalimat (manusia mencampur kalimat pendek dan panjang).
- **SPECIFICITY:** angka, nominal Rupiah, dan nama nyata per 100 kata.
- **SLOP DENSITY:** kepadatan istilah klise/slop dari `slop.json`.
- **FINGERPRINT:** kepadatan karakter tak terlihat, em dash, dan kutip lengkung.
- **VOICE:** penanda bahasa lisan Indonesia, kata ganti personal, dan minimnya pola struktural AI.

Status **LOLOS** butuh skor total **≥ 70** dan tidak ada satu pun indikator di bawah **55**.

## Transparansi (jujur kepada user)

Kelima pengecekan ini adalah **heuristik lokal**, bukan API GPTZero, Originality, atau Turnitin. Tidak ada teks yang diunggah ke mana pun, dan kita tidak pernah menjual klaim "100% tidak terdeteksi". Tujuannya memastikan tulisan terasa alami bagi pembaca dan penonton Instagram Indonesia.

## Urutan eksekusi

1. `python3 humanize.py draft.txt -o clean.txt --report`
2. Baca semua tanda pola struktural lalu tulis ulang kalimat tersebut secara manual.
3. `python3 detect.py draft.txt clean.txt` untuk membuktikan kenaikan skor.
4. Jika belum `LOLOS`, perbaiki indikator terlemah lalu ulang (biasanya cukup 1–2 putaran).
5. Tampilkan **teks hasil bersih beserta skornya** — jangan cuma skornya saja.
