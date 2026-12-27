# novel-bahasa-tengah

Situs: https://bahasa-tengah.vercel.app (pemeriksa bab langsung di browser).

Skill Claude Code untuk menulis dan menulis ulang novel berbahasa Indonesia dalam **bahasa tengah**: tidak baku kaku,
tidak gaul. Bahasanya seperti novel populer yang rapi, mudah dipahami pembaca dari daerah mana pun.

Dibuat dari dua penilaian kurator atas novel penulis sendiri (keduanya 1/10), dari skill lugas milik penulis, dan dari
korpus 171 novel populer Wattpad dan KaryaKarsa yang dibaca lewat browser. Isinya:

- `SKILL.md`: register, daftar kata yang dihindari dan penggantinya, aturan kalimat, target ritme, alur kerja per bab.
- `scripts/cek.py`: pemeriksa bab. Menandai kata lisan, kata kaku, "telah" berulang, penghubung lisan yang menumpuk,
  tanda pisah panjang, frasa khas tulisan mesin, bab di bawah batas kata, "dia" sebagai subjek di narasi (DIA-NARASI),
  "ia" di dalam dialog (IA-DIALOG), "mengapa" dan "Apakah" pembuka pertanyaan di dialog (DIALOG-KAKU), "bilang/kubilang"
  di narasi (BILANG-NARASI), perbandingan "lebih ... dari" (BANDING), dan kapital kata kekerabatan yang tidak seragam (KAPITAL).
  `--uji` menjalankan uji mandiri: setiap detektor harus menyala pada contoh buruk dan diam pada contoh bersih.
- `scripts/ritme.py`: mengukur bab terhadap korpus ("lalu", tag kata/kataku, "seperti", kalimat pendek, kalimat
  berawal Aku, "tidak/tak", "Anda") dan dengan `--rinci` menunjukkan nomor baris yang perlu dirangkai.
- `references/`: riset korpus browser, riset 29 novel, daftar pilihan kata literer, dan checklist narasi.
- `data/baku-terpilih.csv`: ejaan baku yang sudah diverifikasi.
- `TEMUAN.md`: catatan temuan yang mengubah aturan. Diperbarui setiap ada temuan baru.

## Pasang

```bash
git clone https://github.com/VBryanKwandou/novel-bahasa-tengah ~/.claude/skills/novel-bahasa-tengah
```

## Cek bab

```bash
python ~/.claude/skills/novel-bahasa-tengah/scripts/cek.py --uji
python ~/.claude/skills/novel-bahasa-tengah/scripts/cek.py path/ke/bab 1 50 --min 1500
python ~/.claude/skills/novel-bahasa-tengah/scripts/ritme.py path/ke/bab 1 50
python ~/.claude/skills/novel-bahasa-tengah/scripts/ritme.py path/ke/bab 7 7 --rinci
```

File bab bernama `001.txt`, `002.txt`, dan seterusnya. Baris pertama adalah judul.

## Contoh

Kata lisan, sebelum: *"Kancingnya kutuang ke baskom. Pelan, segenggam-segenggam, biar nggak ada yang loncat ke lantai."*

Sesudah: *"Kancing itu kutuang ke baskom plastik, pelan dan segenggam demi segenggam supaya tidak ada yang meloncat ke lantai."*

Ritme, sebelum: *"Aku bercerita tentang Julien. Utang. Bastien. Penculikan. Telepon dari Dominique. Aku bercerita
tentang kelingking Julien di kotak beludru biru."*

Sesudah: *"Aku bercerita tentang Julien, tentang utang, Bastien, penculikan, dan telepon dari Dominique. Kuceritakan
kelingking Julien di kotak beludru biru."*

Lisensi MIT.
