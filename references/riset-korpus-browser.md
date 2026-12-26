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
| "lalu" di narasi (1) | 2,0 | 4,1 | 7,6 → 6,5 | 7,5 → 7,0 |
| tag dialog kata/katanya/kataku (1) | 1,4 | 4,1 | 7,4 → 6,4 | 9,8 → 9,2 |
| "seperti" di narasi (1) | 3,0 | 5,6 | 5,3 → 5,1 | 6,6 → 6,3 |
| "tak" di narasi (1) | 3,9 | 14,4 | 0,0 → 0,7 | 0,0 → 0,4 |
| "tidak" di narasi (1) | 10,0 | 17,5 | 17,3 → 16,4 | 19,2 → 18,7 |
| % kalimat narasi 6 kata atau kurang | 28,0 | 47,8 | 35,4 → 33,9 | 45,7 → 44,3 |
| % kalimat berawal "Aku" (novel orang pertama) (1) | 10,3 | 20,6 | 13,3 → 13,0 | 20,0 → 19,4 |
| pasangan "Aku" beruntun per 100 kalimat (orang pertama) (1) | 0,0 | 3,0 | 1,6 → 1,4 | 4,0 → 3,7 |
| "tidak" per 1.000 kata dialog | 4,2 | 25,9 | 25,8 → 24,2 | 27,6 → 27,1 |
| "Anda" per 1.000 kata dialog | 0,0 | 3,6 | 6,1 → 4,4 | 2,4 → 2,4 |
| kata lisan di narasi | 1,2 | 15,8 | 0,2 → 0,2 | 0,0 → 0,0 |
| kata lisan di dialog | 38,7 | 169,4 | 0,2 → 0,2 | 0,0 → 0,0 |
| panjang kalimat narasi (kata) | 10,9 | 17,4 | 11,7 → 12,1 | 8,8 → 9,0 |

"Sebelum" = bab sebelum putaran ritme 23 Desember 2026, "sesudah" = bab sekarang.

## Kesimpulan

1. Kata lisan di narasi sudah di bawah median korpus sejak putaran November. Pemeriksaan konteks (ritme.py LISAN)
   tidak menemukan lagi sama/pas/terus/kasih dalam arti lisan; sisa di lint adalah pemakaian sah (yang sama, sama
   sekali, terima kasih, terus + kata kerja).
2. Yang tertinggal adalah kebiasaan ritme dari penulisan ulang sebelumnya: "lalu" (pengganti "terus"), tag
   kata/kataku, "seperti", kalimat pendek, kalimat beruntun berawal Aku, dan tidak pernah memakai "tak".
   Semuanya jauh di atas median, sebagian di atas p90.
3. Novel populer memakai "tak" di narasi dan "Anda" hampir tidak pernah muncul di dialog. Sapaan hormat ditulis
   dengan gelar ("Padre sudah melapor?"), bukan Anda.
4. Batas di scripts/ritme.py diambil dari tabel ini: p90 sebagai batas per bab, median sebagai target. Untuk kalimat
   pendek batasnya 35 persen, di bawah p90, karena kurator mengeluhkan narasi pendek-pendek.

## Catatan

- Sampel Wattpad condong ke genre romansa populer (CEO, perjodohan, badboy). Ini memang pembaca sasaran, tetapi
  bukan gambaran sastra Indonesia secara umum.
- Angka per novel dari 1.000 sampai 3.000 kata cukup berisik; median dan p90 dari ratusan novel lebih stabil.
- "kata" sebagai kata benda ikut terhitung sebagai tag di korpus dan di novel kita, jadi perbandingannya setara.
