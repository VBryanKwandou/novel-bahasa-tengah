---
name: novel-bahasa-tengah
description: Menulis dan menulis ulang bab novel berbahasa Indonesia untuk Wattpad/KaryaKarsa dalam "bahasa tengah" (tidak baku kaku, tidak gaul), mengukur ritme bab terhadap korpus novel populer, lalu lint dan terbitkan ulang. Gabungan skill lugas (pola tulisan AI, struktur), auditor-bahasa-novel-indonesia (PUEBI, pilihan kata, ketegangan, POV), pedoman novel Bryan Kwandou, dan alur terbit KaryaKarsa. Pakai saat diminta menulis bab baru, memperbaiki bahasa bab, menaikkan nilai kurator, atau mengaudit novel Indonesia.
---

# Novel bahasa tengah

Dibuat 2026-11-25 dari: `lugas` (C:\Users\arche\.claude\skills\lugas), `auditor-bahasa-novel-indonesia`,
E:\Download\bryan-kwandou\novels\PEDOMAN-BAHASA-BAKU.md, dan alur ~/.higgsfield/kk. Kalau berbeda, urutan menang:
keputusan pengguna terbaru > pedoman novel > skill ini > lugas/auditor.

## 1. Register: bahasa tengah

Seperti novel populer yang rapi: kosakata sehari-hari yang dipahami pembaca dari daerah mana pun, kalimat lancar.

| Hindari (kaku/arkais) | Pakai |
|---|---|
| tatkala, kala itu | saat, ketika |
| engkau, dikau | kamu |
| nan, adapun, hendak | yang, (buang), mau/ingin |
| menyantap, bersantap | makan |
| sesungguhnya | sebenarnya |
| telah (berulang) | sudah |
| ia di dalam dialog | dia di dialog; ia tetap di narasi. Monolog panjang tokoh tua yang bercerita paling sering bocor ("Ia tidak pernah datang"). cek.py menandai IA-DIALOG |
| dia sebagai subjek di narasi | ia ("Setelah aku selesai, ia memandang ke luar jendela"); dia tetap di posisi objek, sesudah preposisi, dan kalimat celah ("dia yang menciumku"). cek.py menandai DIA-NARASI |

| Hindari (gaul/Jakarta) | Pakai |
|---|---|
| nggak/enggak/gak | tidak, tak |
| udah, banget, kayak, aja, doang | sudah, sekali/sangat, seperti, saja, hanya |
| gitu/gini/gimana, emang | begitu/begini/bagaimana, memang |
| bikin, kelar, ngapain, bilang, ngomong | membuat, selesai, untuk apa, berkata/menyuruh/mengaku/menjawab, bicara |
| ngerti, mikir, inget, seneng, capek | mengerti, berpikir, ingat, senang, lelah |
| kasih, abis, dateng, liat, ketemu, nemu, nyari | memberi, habis/setelah, datang, lihat, bertemu, menemukan, mencari |
| cuma, bareng, gede, bener/beneran, barusan, bego | hanya, bersama, besar, benar/sungguh, baru saja, bodoh |
| sama (dan), pas (saat), terus (lalu) | dan/dengan, saat, lalu |
| ng-/ny-/-in lisan (ngitung, nyopot, bersihin) | menghitung, melepas, membersihkan |
| sih, dong, deh, kok, nih, tuh, kan | buang; "ya" dan "tak" boleh di dialog |

Dialog: santai tetapi bersih. "Kamu sudah makan?" "Jangan begitu." "Aku tidak tahu."
Di dialog pakai "kenapa", bukan "mengapa"; buang "Apakah" di awal pertanyaan ("Dia pernah ke sini?"). "Saya/Anda" hanya
kepada orang yang dihormati atau asing (Senhora, polisi, dokter). Sapaan hormat lebih wajar ditulis dengan gelar yang
sudah dipakai tokoh itu daripada "Anda": "Padre sudah melapor kepada uskup?", "Dona Teresa mau teh?", "Mademoiselle
boleh pulang." Di korpus, median "Anda" 0 per 1.000 kata dialog. Data 29 novel populer: references/riset-29-novel.md.

| Latar | Sapaan pengganti "Anda" | Pengganti "terima kasih" |
|---|---|---|
| Portugis | Senhor, Senhora, Dona, Padre | Obrigado (penutur laki-laki), Obrigada (perempuan); di narasi `<em>obrigado</em>` |
| Prancis | Madame, Mademoiselle, Commandant, Capitaine | Merci; "Jangan berterima kasih" menjadi "Simpan merci Madame untuk jaksa" |

Tokoh yang akrab, atau yang sengaja merendahkan lawan bicaranya, memakai "kamu". Lint novel menandai "kasih" di dalam
"terima kasih" dan "bilang" di dialog, jadi keduanya diganti, bukan dibiarkan sebagai sisa sah. Catatan, SMS, surat,
buku besar, dan frasa asing ditulis miring dengan `<em>`.

Perbandingan memakai "daripada": "lebih tinggi daripada aku", "lebih kecil daripada biasanya". "Dari" tetap untuk
jumlah ("lebih dari dua jam") dan tempat ("lebih jauh dari rumah"). cek.py menandai BANDING.

Tulis "persis seperti yang ia lakukan", bukan "persis yang ia lakukan" atau "persis saat ...". Jangan menggantinya
dengan "sama dengan", karena lint menandai "sama" (kurator menandainya). Kalau jatah *seperti* bab itu sudah tipis,
susun ulang: "hal yang juga ia lakukan di ruang ganti". Istilah campuran Inggris yang punya padanan umum diganti di
seluruh novel sekaligus, misalnya "kabel ties" menjadi "pengikat kabel".

Kata kekerabatan yang dipakai narator sebagai nama atau acuan ditulis kapital di mana pun (PUEBI): "flat Nenek",
"dapur Nenek", "mewarisinya dari Nenek". Huruf kecil hanya untuk makna umum ("seorang nenek di ranjang sebelah",
"ibu jari", "ibu-ibu") dan bentuk milik ("nenek saya", "nenek Senhora", "ayah Marta"). Cuplikan berorang ketiga
menulis "nenek Leonor" atau "neneknya", bukan "Nenek". cek.py menandai KAPITAL bila satu novel mencampur keduanya.

Daftar padanan lengkap dan checklist narasi: references/pilihan-kata-literer.md dan references/checklist-narasi.md (tanda (K) = terlalu kaku untuk register ini).

## 2. Kalimat (masalah kurator: potongan pendek, hubungan tidak jelas)

- Gabungkan potongan berurutan dengan penghubung: karena, sehingga, sementara, ketika, lalu, tetapi, padahal.
- Setiap kalimat jelas siapa melakukan apa. Paragraf narasi 3 sampai 6 kalimat yang terhubung.
- Kalimat lanjutan tanpa subjek mewarisi subjek kalimat sebelumnya. "Telinga Ibu belum pernah kulihat. Selalu
  digelung." berarti telinganya yang digelung. Tulis subjeknya: "Rambut Ibu selalu digelung."
- Kalimat pendek hanya di puncak ketegangan, beberapa per adegan.
- Obat potongan pendek jangan sampai menjadi kalimat raksasa. Kalimat 45 kata ke atas dibaca satu per satu dan dipecah
  bila subjek dan predikatnya dipisah dua anak kalimat atau lebih, bila ada dua "padahal" atau lima "yang", atau bila
  keterangannya bisa menempel ke kata yang salah ("polisi muda di kota kecil yang sedang mencari"). Daftar benda yang
  diawali titik dua boleh tetap panjang. Kata ganti di posisi objek memakai "dia", bukan "ia".
- Tidak berbunga-bunga, tanpa kiasan klise, detail konkret tetap (bunyi, bau, tangan, benda).
- Pola AI dari lugas tetap dibuang: penjelasan ulang yang baru dibaca, daftar tiga simetris, akhir yang merangkum,
  frasa "menggantung di udara", "waktu seakan berhenti", "tanpa sadar menahan napas".

### Ritme terukur

Setelah kata lisan bersih, yang tertinggal adalah kebiasaan ritme dari penulisan ulang. Angka dari korpus novel populer
yang dibaca lewat browser (references/riset-korpus-browser.md). Periksa dengan
`python scripts/ritme.py FOLDER_BAB NNN NNN --rinci`: angka per bab (">" = di atas p90 korpus) dan nomor baris setiap
deret kalimat pendek, deret Aku, tag, "lalu", dan "seperti".

| Kebiasaan | Target per bab (sekitar 1.500 kata narasi) | Cara memperbaiki |
|---|---|---|
| "lalu" | paling banyak 4 | hapus bila urutan sudah jelas, pakai koma atau "dan", sesekali "kemudian" atau "setelah itu" |
| tag kata/katanya/kataku | paling banyak 4 | hapus bila pembicara jelas dari giliran bicara, atau ganti dengan gerakan si pembicara |
| "seperti" | paling banyak 5 | simpan perbandingan yang konkret dan segar, buang yang klise atau dobel |
| kalimat narasi 6 kata atau kurang | 30 persen atau kurang | rangkai dengan penghubung; potongan hanya di puncak ketegangan; teks dokumen dibiarkan |
| kalimat berawal Aku | 15 persen atau kurang, tidak 3 beruntun | mulai dari waktu, tempat, benda, tokoh lain, atau pakai bentuk kutulis/kuambil |
| "tak" | sekitar 1 untuk setiap 3 atau 4 "tidak" | "tak lama", "tak ada", "aku tak tahu" |
| "tidak" di narasi | paling banyak 17,5 per 1.000 kata | sebagian jadi "tak", atau kalimat positif ("membisu", "tetap di tempat") |

Memindahkan kebiasaan tidak dihitung sebagai perbaikan: "lalu" yang diganti semuanya dengan "kemudian" tetap terbaca
mekanis.

Penghitung ritme membaca kata, bukan makna. "tahun lalu" ikut dihitung sebagai "lalu" (pakai "silam" atau
"sebelumnya"), "kata lain" dan "satu kata" ikut dihitung sebagai tag, dan tag yang menempel di belakang dialog ("ucapku.")
dihitung sebagai kalimat pendek. Batas pendek dihitung dari kalimat 6 kata atau kurang, jadi kalimat pendek yang
dipertahankan cukup diberi satu keterangan tempat atau cara.

## 3. Isi dan larangan tetap

1. Plot, urutan adegan, nama, angka, tanggal, dialog, akhir bab tidak berubah. Tidak ada fakta atau tokoh baru.
2. Tanpa tanda pisah panjang (— – --). Tanpa unsur Indonesia (tempat, makanan, sapaan pak/bu/mas/kak/om/tante, ktp).
3. Minimal 1.500 kata per bab di luar judul. Baris pertama file = judul. Tag `<em>` dipertahankan.
4. Adegan ranjang kiasan. Kekerasan boleh di halaman, tanpa detail cara membunuh atau dosis obat.

### Kesinambungan

Bab ekstra (narator tokoh lain) mengulang peristiwa bab utama dari mata lain, dan di situlah fakta paling sering
bertabrakan. Sebelum menulis ulang ekstra, cari (grep) nama tempat, jam, umur, dan kalimat terakhir tokoh di bab utama.

- Hari dalam seminggu dicek dengan Python (`datetime.date(2015,10,15).strftime('%A')`), bukan ditebak.
- Umur dihitung dari satu tahun acuan yang sudah tertulis (tahun lahir, umur pada tahun tertentu) untuk setiap tokoh.
- Kalau ekstra yang benar dan bab utama yang keliru, bab utama ikut diperbaiki dan ikut diterbitkan ulang.
- Jam dalam satu adegan dibaca berurutan: tokoh yang datang "pukul sebelas lewat empat puluh" tidak boleh disusul
  tokoh lain "pukul setengah dua belas".
- Pengetahuan narator ikut dicek, bukan hanya tanggal. Rahasia yang baru diakui tokoh di bab 32 tidak boleh sudah
  diketahui narator di bab 2. Untuk setiap benda atau rahasia penting (jam tangan, surat, utang), grep semua
  kemunculannya dan susun urutan: kapan terjadi, kapan narator tahu, dari siapa. Hal yang sama berlaku untuk tokoh
  lain: tokoh yang tahu sesuatu harus pernah diberi tahu atau melihatnya di halaman sebelumnya.
- Logika fisik dalam satu adegan dibaca ulang: siapa memegang apa, benda menghadap ke atas atau terbalik, rantai pintu
  terpasang atau dilepas, di mana tokoh berada saat mengucapkan "rumah ini", berapa ujung meja makan.
- Fakta lokal yang tidak bisa dipastikan (nomor rute bus, jadwal, wilayah keuskupan) dibuat umum, bukan ditebak.
- Kalimat yang dikutip ulang tokoh dari bab lain dicocokkan kata demi kata dengan bab asalnya. Ancaman, janji, dan
  ucapan tokoh lain paling sering berubah makna saat diingat ("kalau tanda tangan, kamu pulang" tertukar dengan
  "kalau tidak, pulang dalam kantong"; pernyataan berubah menjadi pertanyaan).
- Urutan dan arah benda yang disebut dua kali harus searah: kalau lembar 1980 paling atas di ikatan pertama, lembar
  2025 paling bawah di ikatan terakhir. Ciri tulisan tangan memakai kata yang sama di setiap bab ("nyaris tegak,
  sedikit miring ke kanan"), bukan "tegak" di satu bab dan "miring" di bab lain.
- Nasihat tokoh dibaca sebagai logika: "kalau ingin tahu siapa penjualnya, tanyakan kepada penjualnya" berputar.
- Angka, durasi, atau nama tempat yang diubah di satu bab di-grep ke seluruh novel sebelum disimpan. "Lima jam" yang
  menjadi "empat jam lebih" di satu bab masih diingat "lima jam" di bab berikutnya; nama alun-alun yang dibuat umum
  di satu bab masih disebut di dua bab sesudahnya. Nama yang menjadi sandaran bab-bab akhir dipertahankan.
- Benda yang menjadi alasan sebuah adegan dicek letak terakhirnya. Tokoh tidak bisa disuruh mengambil kacamata yang
  sudah ia ambil dua bab sebelumnya, dan penggantinya tidak boleh benda yang sudah ada di tas pemiliknya. Luka juga
  punya keadaan: tangan yang masih dibungkus saputangan tidak dilihat tokoh lain sebagai "perban".
- Adegan yang diceritakan dua kali (lewat dialog, lalu dari sudut pandang tokoh itu sendiri di bab lain) disamakan:
  tempat, siapa yang ada, siapa melakukan apa, dan urutan hari.
- Kehadiran tokoh dicek di bab tempat rencana itu terjadi. Kalau satu bab berkata "dia tinggal di rumah bersama Ibu",
  bab pesta harus menaruh Ibu di rumah, bukan di kapal. Hal yang sama untuk cerita sampul: yang dikatakan tokoh kepada
  lawan ("dia sedang bersembunyi") harus sama dengan yang ia katakan di telepon dua bab kemudian.
- Selisih hari dihitung dari tanggal yang tertulis, bukan dikira: "empat hari lagi" dari Selasa ke Jumat salah, begitu
  pula "kemarin pagi" untuk hari Senin kalau babnya Rabu malam. Jam menentukan kata: 11.52 itu siang.
- Angka yang diucapkan lebih dari satu tokoh (lama menolak, lama bertugas, umur) di-grep dan disamakan. Tokoh tidak
  boleh berkata "dua puluh tahun" kalau di bab sebelumnya ia sendiri berkata dua puluh tiga.
- Tokoh yang sudah diperkenalkan lengkap (umur, riwayat) tidak diperkenalkan ulang dengan riwayat yang sama di bab
  kemudian. Ganti dengan rujukan ke pertemuan terakhir.
- Fakta dunia nyata yang bisa dihitung dicek: fase bulan untuk malam bertanggal (sehari setelah bulan baru tidak ada
  bulan lewat tengah malam), jam fajar untuk pagi bertanggal, sisi lalu lintas negara latar (Portugal dan Prancis
  lajur kanan: menyalip di kiri, bahu jalan di kanan), dan warna rambu (autoestrada Portugal biru).
- Menghapus detail juga di-grep dulu ke seluruh novel. "Bibinya tuli" yang dikira bertabrakan ternyata ditulis lagi di
  bab lain dan memang benar.
- Bab yang menceritakan ulang adegan pembuka dari mata tokoh lain ditulis sambil membuka adegan aslinya: tempat
  menunggu, lift atau tangga, siapa lari ke mana, urutan ucapan dan tindakan, jam. Dialog boleh tetap, detail fisik
  mengikuti adegan asli.
- Cuplikan dicek ulang setiap kali babnya berubah. Cuplikan yang menyebut tempat atau fakta yang sudah dibuang dari
  bab (tokoh menelepon "dari Lisbon") ikut ditulis ulang sebelum bab diterbitkan ulang.
- Adegan yang diceritakan lebih dari dua kali dibuatkan daftar kecil sebelum ekstra terakhirnya ditulis: setiap bab
  yang menyentuhnya, siapa hadir, siapa tahu apa, dan kalimat yang diucapkan. Pagi bom di Garam muncul di lima bab, dan
  ekstra harus cocok dengan kelimanya, termasuk tindakan tokoh lain yang hanya disebut sambil lalu (ponsel yang
  dipinjam pukul tujuh).
- Satu konvensi lantai untuk seluruh novel. Di novel ini lantai satu = lantai dasar, jadi *primeiro andar*, *first
  floor*, dan *premier étage* = lantai dua. Setelah mengubah lantai, grep `lantai (satu|dua|tiga|1|2|3)` ke seluruh novel.
- Benda, layanan, dan teknologi yang punya tahun mulai (nama kereta, model ponsel, aplikasi) dicek terhadap tahun
  adegan. Kereta Alfa Porto-Lisbon baru ada tahun 1987.
- Kalau tokoh melarang atau merencanakan sesuatu lalu bab lain menunjukkan hal itu tetap terjadi, salah satu bab memuat
  jembatannya (tokoh tahu larangannya akan dilanggar, atau pelanggarannya terlihat). Tanpa jembatan, pembaca mengira
  salah tulis.
- Bilangan yang bisa terbaca ganda ditulis dengan satuannya: "enam puluh dua tarikan napas", bukan "napas pelan, enam
  puluh dua".
- Sebelum menyelaraskan satu fakta ke satu bab, grep fakta itu di semua bab. Kalau dua bab memberi dua titik awal
  untuk kebiasaan yang sama (niat di satu bab, tindakan di bab lain), pakai yang diketahui narator bab yang sedang
  diperbaiki. Menyelaraskan ke bab pertama yang ditemukan bisa mematahkan bab ketiga.
- Balasan yang menjawab ucapan lama dibuat dikenali sebagai kutipan ("Dulu aku berkata tidak ada pintu"), bukan
  parafrase yang maknanya bergeser.
- Ekstra yang menceritakan ulang adegan dari mata pelakunya memuat setiap tindakan yang di bab utama diakui pelaku
  itu: luka yang katanya ia dapat di sana, kertas yang katanya ia selipkan. Tindakan itu juga harus mungkin secara
  fisik. Kertas yang menyebut kartu SIM baru bisa ditulis sesudah kartunya dicabut. Kalau narator bab utama terus
  menatap pelaku, beri narator itu saat tidak melihat (memejamkan mata) dan tulis saat itu di kedua bab.
- Tulisan yang dikutip lebih dari sekali (kertas, surat, pesan) ditulis sama persis setiap kali. Grep isinya ke
  seluruh novel. Kutipan yang membuang kalimat pertamanya terbaca seperti kertas lain.
- Benda serupa dicatat terpisah: pemilik, tempat biasanya, dan nasibnya (dibuang, dikembalikan, disita). Di Garam ada
  dua ponsel yang sama-sama dipakai untuk "menelepon Lou": ponsel cadangan biru dari laci (dibuang ke laut di bab
  13) dan ponsel Paola di meja dapur (dipinjam pagi bom). Penyelaras yang hanya mencocokkan frasa akan mencampur
  keduanya.

## 4. Alur kerja per bab

1. Baca bab utuh. Catat fakta: nama, angka, urutan adegan, kalimat akhir.
2. Tulis ulang seluruh bab sekaligus (bukan cari-ganti kata), mengikuti §1 dan §2.
3. Simpan, jalankan `python scripts/cek.py FOLDER_BAB NNN NNN` (skrip skill ini), `python scripts/ritme.py FOLDER_BAB
   NNN NNN`, dan `python lint.py NNN NNN` di folder novel kalau ada (lint novel juga memeriksa unsur Indonesia). Target:
   tanpa KATA/DASH/AI/KAKU/KAPITAL/BANDING/DIA-NARASI/IA-DIALOG/DIALOG-KAKU/BILANG-NARASI, LISAN 0, PENGHUBUNG wajar (sisa sah: "sama" = serupa, "terus" = terus-menerus, "pas" =
   cocok, "bilang" di dialog), dan tanpa ">" di ritme.py kecuali ada alasan yang dicatat. "tanah liat" bukan lisan.
   Untuk novel panjang, kerjakan per bab berurutan dan catat satu baris per bab di file progres (sebelum, sesudah,
   catatan), supaya pekerjaan bisa dilanjutkan kalau terhenti.
   Temuan baru (kata lolos, salah positif, keluhan kurator) dicatat di TEMUAN.md dan daftar di §1 serta cek.py diperbarui.
   Setiap kali regex di cek.py diubah, jalankan `python scripts/cek.py --uji`: setiap detektor harus menyala pada contoh
   buruk dan diam pada contoh bersih. Laporan "bermasalah 0" tidak berarti apa-apa kalau detektornya mati.
4. Kalau drive E penuh (cek `(Get-PSDrive E).Free`), tulis dulu ke scratchpad di C:, lint di sana, lalu salin dan `cmp`.
5. Jangan menyerahkan ke agen latar kalau pengguna minta kerja di agen utama. Kerja paralel tetap bisa dilakukan di
   agen utama: perintah latar (antrean terbit), beberapa panggilan alat sekaligus, dan sekitar 20 bab per putaran.

## 5. Terbit ulang ke KaryaKarsa

Browser Antigravity CDP 9223 (lihat memori). Semua lewat halaman situs di browser yang login, tanpa API KaryaKarsa.
Dari C:\Users\arche\.higgsfield, tambahkan baris `NOVEL NNN` ke kk/g/antre.txt; pekerja kk/g/antre.sh yang berjalan
di latar memanggil terbit1.sh untuk setiap baris (peta post di kk/g/peta.txt). Satu pekerja saja; baris STOP
menghentikannya. Setelah terbit, cekpublik.js membaca halaman publik dan mencatat `COCOK` (judul, cuplikan, jumlah
paragraf) atau `BEDA` di kk/g/terbit-ritme.log. Baris tanpa hasil diperiksa ulang dengan kk/g/verifikasi.sh.
Gambar lama dipertahankan. Harga: bab 1 sampai 15 Gratis, 16+ berbayar.
Sebelum menyalakan pekerja, pastikan `curl 127.0.0.1:9223/json/version` menjawab dan status login dicek lewat DOM
dashboard; kalau port mati, pekerja menandai setiap bab GAGAL dalam hitungan detik. Baris log "OK ... ERR timeout"
berarti bab terbit tetapi belum terverifikasi, jadi bab itu dimasukkan lagi ke antrean.

### Cuplikan

Setiap bab punya satu baris `NNN|teks` di kk/g/cuplikan-NOVEL-baru.txt; terbit gagal kalau barisnya tidak ada.

- Panjang 240 sampai 270 karakter (diukur dengan `len()` Python).
- Orang ketiga, walaupun babnya orang pertama. Nama tokoh ditulis lengkap sekali.
- Hanya fakta yang ada di bab versi terbaru. Setelah bab ditulis ulang, cuplikannya dibaca ulang terhadap isi baru.
- Tidak membuka akhir bab; cukup sampai pertanyaan yang membuat pembaca membuka bab.
- Kata kekerabatan mengikuti sudut pandang cuplikan: "nenek Leonor" atau "neneknya", bukan "Nenek".

## 6. Audit dan nilai (bila diminta)

Format auditor: Kekuatan (2 sampai 4) → Saran (sebelum → sesudah + alasan) → Nilai 1 sampai 10 + alasan.
9-10 rapi dan siap terbit; 7-8 sisa sedikit kata lisan; 5-6 masih lisan; 3-4 banyak salah; 1-2 sulit dibaca.
Checklist A sampai F dan contoh audit sinopsis Garam dan Mesiu: references/checklist-narasi.md. Komentar selalu dalam
bahasa Indonesia.

## 7. Kurasi naskah utuh (bila diminta)

Diadaptasi dari ns-manuscript-evaluator (leemain88/novel-skills, MIT). Beri nilai 1 sampai 10 untuk enam pilar, masing-masing
dengan bukti dari bab dan adegan nyata: struktur cerita, kedalaman tokoh, tempo, dampak emosi, kekhasan suara, orisinalitas.
Tambahkan pilar ketujuh yang dinilai kurator Indonesia: bahasa (register, kelancaran kalimat, PUEBI). Tutup dengan tiga
kekuatan untuk sinopsis dan tiga bagian yang perlu dipoles. Nilai jujur; jangan menaikkan angka karena diminta.

Kurator membaca sinopsis dengan suara keras. Sinopsis harus enak diucapkan: nama tokoh yang sulit dilafalkan
(kurator tersandung "Noémie Castel", "Julien") cukup ditulis sekali dengan ejaan asli, lalu dipakai konsisten.

## 8. Sumber

lugas (skill pribadi penulis, belum publik), auditor-bahasa-novel-indonesia (dari pengguna), leemain88/novel-skills (MIT, pilar kurasi),
prodhokter/dataset-kbbi-indonesia (MIT, dipakai sebagian setelah diverifikasi: data/baku-terpilih.csv). Pembanding yang
dibaca: alvinindra/bahasa-skills, fathurwithyou/indonesia-eyd-writing-skill, barkahss/simple-indonesia,
nozomicreative/lancar-indonesia. Tidak satu pun menangani ragam cakapan fiksi (sama, pas, terus, nyopotnya); aturan itu
ditulis sendiri di §1.
Ditambahkan 2026-11-26: RamaAditya49/tutur (tutur-humanizer: register baku-santai, bukan gaul, bukan birokratis),
pataanggs/indonesian-writing-skills (frasa-terlarang.md: "hiruk pikuk", paralelisme negatif, klausa ekor, kosakata slop;
dipakai sebagai pola SLOP di cek.py), ardianryan/eyd-v (EYD V terstruktur, rujukan ejaan).
Ditambahkan 2026-12-23: korpus 171 novel populer (100 karya gratis KaryaKarsa, 71 cerita Wattpad) yang dibaca lewat
browser halaman demi halaman, tanpa API situs. Wattpad menghentikan pembacaan dengan pemeriksaan "bukan bot" setelah 71
cerita; pemeriksaan itu tidak dilewati. Dasar batas scripts/ritme.py: references/riset-korpus-browser.md.
