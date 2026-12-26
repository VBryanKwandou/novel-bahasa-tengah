# Riset 171 novel populer: ritme dan pilihan kata

Tanggal: 2026-12-23. Sampel: 100 karya gratis KaryaKarsa dan 71 cerita Wattpad berbahasa Indonesia, 524.543 kata (31 novel orang pertama).

## Cara mengumpulkan (tanpa API situs)

Semua teks dibaca lewat browser yang sudah login, satu halaman demi satu halaman: buka halaman, gulir, baca teks yang
tampil. Tidak ada panggilan ke API Wattpad atau KaryaKarsa.

- Wattpad: 50 kata kunci genre populer (perjodohan, ceo, mafia, sma, horor, pesantren, dan lain-lain) di halaman
  pencarian. Cerita dengan minimal 4 bab, diurut menurut jumlah pembaca. Dibaca bab 2 sampai 4, melewati bab pertama
  dan bab non-cerita (cast, visual, prolog, pengumuman), sampai sekitar 2.500 kata per cerita.
- KaryaKarsa: karya gratis dari halaman pencarian (sekitar 45 kata kunci), paling banyak 4 karya per kreator,
  teks dibaca dari halaman baca.
- Bahasa ditentukan dari teks bab dengan kata penanda (Indonesia, Melayu, Inggris). Lolos bila bahasa Indonesia dan
  minimal 800 kata.

Kesalahan yang diperbaiki di tengah jalan: penentuan bahasa dari halaman cerita Wattpad salah karena halaman itu
memuat rekomendasi berbahasa Inggris (31 cerita Indonesia ditolak sebagai Inggris), dan jeda 4,5 detik terlalu
pendek sehingga 240 kunjungan membaca 0 kata. Keduanya dikunjungi ulang.

## Hasil

Angka per 1.000 kata narasi kecuali disebut lain. Narasi = teks di luar tanda kutip. Baris bertanda (1) memakai
subset 31 novel orang pertama, karena kedua novel kita bernarator aku.

| Ukuran | Median | p90 | Ubin sebelum → sesudah | Garam sebelum → sesudah |
|---|---:|---:|---:|---:|
| "lalu" di narasi (1) | 2,0 | 4,1 | 7,6 → 1,5 | 7,5 → 0,9 |
| tag dialog kata/katanya/kataku (1) | 1,4 | 4,1 | 7,4 → 1,8 | 9,8 → 1,6 |
| "seperti" di narasi (1) | 3,0 | 5,6 | 5,3 → 2,8 | 6,6 → 2,7 |
| "tak" di narasi (1) | 3,9 | 14,4 | 0,0 → 3,2 | 0,0 → 4,6 |
| "tidak" di narasi (1) | 10,0 | 17,5 | 17,3 → 12,6 | 19,2 → 11,3 |
| % kalimat narasi 6 kata atau kurang | 28,0 | 47,8 | 35,4 → 27,0 | 45,7 → 24,0 |
| % kalimat berawal "Aku" (novel orang pertama) (1) | 10,3 | 20,6 | 13,3 → 10,9 | 20,0 → 12,9 |
| pasangan "Aku" beruntun per 100 kalimat (orang pertama) (1) | 0,0 | 3,0 | 1,6 → 0,5 | 4,0 → 0,5 |
| "tidak" per 1.000 kata dialog | 4,2 | 25,9 | 25,8 → 21,7 | 27,6 → 24,8 |
| "Anda" per 1.000 kata dialog | 0,0 | 3,6 | 6,1 → 0,3 | 2,4 → 0,2 |
| kata lisan di narasi | 1,2 | 15,8 | 0,2 → 0,0 | 0,0 → 0,0 |
| kata lisan di dialog | 38,7 | 169,4 | 0,2 → 0,0 | 0,0 → 0,0 |
| panjang kalimat narasi (kata) | 10,9 | 17,4 | 11,7 → 13,1 | 8,8 → 12,1 |

"Sebelum" = bab sebelum putaran ritme 23 Desember 2026, "sesudah" = bab sekarang.

## Kesimpulan

1. Kata lisan di narasi sudah di bawah median korpus sejak putaran November. Pemeriksaan konteks (ritme.py LISAN)
   tidak menemukan lagi sama/pas/terus/kasih dalam arti lisan; sisa di lint adalah pemakaian sah (yang sama, sama
   sekali, terima kasih, terus + kata kerja).
2. Yang tertinggal adalah kebiasaan ritme dari penulisan ulang sebelumnya: "lalu" (pengganti "terus"), tag
   kata/kataku, "seperti", kalimat pendek, kalimat beruntun berawal Aku, dan tidak pernah memakai "tak".
   Semuanya jauh di atas median, sebagian di atas p90 (kolom "sebelum").
3. Novel populer memakai "tak" di narasi dan "Anda" hampir tidak pernah muncul di dialog. Sapaan hormat ditulis
   dengan gelar ("Padre sudah melapor?"), bukan Anda.
4. Batas di scripts/ritme.py diambil dari tabel ini: p90 sebagai batas per bab, median sebagai target. Untuk kalimat
   pendek batasnya 35 persen, di bawah p90, karena kurator mengeluhkan narasi pendek-pendek.
5. Sesudah putaran kedua (26 Desember 2026), kolom "sesudah": "lalu", tag, "seperti", kalimat pendek, dan kalimat
   berawal Aku di kedua novel berada di sekitar atau di bawah median korpus, "tak" sudah dipakai, dan "Anda" di
   dialog hampir nol. Lint novel juga bersih dari "terima kasih" dan "bilang", yang kini diganti kata asing tokoh dan
   berkata/menyuruh/mengaku.

## Catatan

- Sampel Wattpad condong ke genre romansa populer (CEO, perjodohan, badboy). Ini memang pembaca sasaran, tetapi
  bukan gambaran sastra Indonesia secara umum.
- Angka per novel dari 1.000 sampai 3.000 kata cukup berisik; median dan p90 dari ratusan novel lebih stabil.
- "kata" sebagai kata benda ikut terhitung sebagai tag di korpus dan di novel kita, jadi perbandingannya setara.
