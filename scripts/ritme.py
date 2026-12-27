"""ritme.py FOLDER_BAB [dari] [sampai] [--rinci]

Ukur ritme dan pilihan kata bab novel terhadap batas korpus novel populer Indonesia
(Wattpad + KaryaKarsa, dikumpulkan lewat browser, lihat references/riset-500-novel.md).

Per bab (angka per 1000 kata narasi kecuali disebut lain):
  seperti, lalu, tag (kata/katanya/kataku sebagai tag dialog), tidakN (tidak di narasi),
  pendek (% kalimat narasi <= 6 kata), deret3 (deret >= 3 kalimat pendek per 100 kalimat),
  awalAku (% kalimat narasi berawal Aku/Ku), akuruntun (pasangan Aku beruntun per 100 kalimat),
  anda, tidakD (per 1000 kata dialog).
Nilai di atas BATAS diberi tanda ">". --rinci mencetak nomor baris (baris 1 = judul) untuk:
  DERET   deret >= 3 kalimat narasi pendek berurutan (gabungkan kecuali di puncak ketegangan)
  AKU     >= 3 kalimat berurutan berawal Aku/Ku (ubah susunan, mulai dari benda, orang lain, atau keterangan)
  LISAN   sama/pas/terus/kasih/bilang/copot dalam arti lisan di narasi (lihat SKILL.md 1)
  TAG, LALU, SEPERTI  baris yang memuatnya, untuk dikurangi sampai di bawah batas
Keluar dengan kode 1 kalau ada bab di atas batas atau ada LISAN.
"""
import re, sys
from pathlib import Path

# Batas per bab = p90 korpus (subset orang pertama bila lebih ketat), kecuali "pendek": kurator mengeluhkan narasi
# pendek-pendek, jadi batasnya di bawah p90 (47,8). Target = median korpus. Diperbarui setiap korpus bertambah.
# Korpus 2026-12-23 sementara: 171 novel (KaryaKarsa 100, Wattpad 71), 31 di antaranya orang pertama.
BATAS = dict(seperti=5.0, lalu=4.1, tag=4.1, tidakN=17.5, pendek=35.0, deret3=2.7, awalAku=20.6,
             akuruntun=3.0, anda=3.6, tidakD=25.9)
TARGET = dict(seperti=3.0, lalu=2.0, tag=1.4, pendek=28.0, deret3=0.8, awalAku=10.3, akuruntun=0.0)

argv = sys.argv[1:]
RINCI = "--rinci" in argv
argv = [x for x in argv if not x.startswith("--")]
if not argv:
    sys.exit(__doc__)
B = Path(argv[0]); a = int(argv[1]) if len(argv) > 1 else 1; z = int(argv[2]) if len(argv) > 2 else 9999

Q = re.compile(r'["\u201c\u201d][^"\u201c\u201d\n]{0,800}["\u201c\u201d]')
NAMA = r"[A-Z][a-z\u00e0-\u00ff]+"
ORANG = r"(?:aku|dia|kamu|kau|mereka|kami|kita|beliau|ibu\w*|ayah\w*|nenek\w*|kakek\w*|adik\w*|kakak\w*|paman\w*|bibi\w*|suami\w*|istri\w*|anak\w*|teman\w*|" + NAMA + ")"
LISAN = [
    ("sama", re.compile(r"\bsama\s+" + ORANG + r"\b")),
    ("pas", re.compile(r"\b[Pp]as\s+(?:aku|dia|kamu|kami|kita|mereka|itu|sedang|lagi|masih|baru|mau|" + NAMA + r")\b|(?:^|[.!?,;]\s+)[Pp]as\b")),
    ("terus", re.compile(r"(?:^|[.!?,;]\s+)[Tt]erus\b(?![- ]menerus| terang)|\bterus\s+(?:aku|dia|kamu|kami|kita|mereka|" + NAMA + r")\b")),
    ("kasih", re.compile(r"(?<![Tt]erima )\b(?:di|ng|ku|kau)?kasih\b(?!\s+sayang)")),
    ("bilang", re.compile(r"\b(?:ku|kau|di)?bilang\w*", re.I)),
    ("copot", re.compile(r"\b(?:nyopot|copot|dicopot|kecopot)\w*", re.I)),
]
TAG = re.compile(r"\bkata(?:nya|ku|mu)?\b", re.I)


def kalimat(par):
    """Pecah paragraf narasi menjadi kalimat. Tidak memotong inisial ("J. Lobo") dan membuang sisa tag dialog
    yang berawal huruf kecil ("kata Teresa.") karena itu bukan kalimat narasi."""
    ks = [x.strip() for x in re.split(r"(?<=[.!?])(?<!\b[A-Z]\.)\s+", par) if x.strip()]
    return [x for x in ks if not re.match(r"[a-z]", x)]


def per(n, w):
    return n * 1000 / max(w, 1)


def ukur(baris):
    """baris: daftar (nomor_baris, teks). Kembalikan (angka, daftar_titik)."""
    teks = "\n".join(t for _, t in baris)
    narr = Q.sub(" ", teks); dial = " ".join(Q.findall(teks))
    wn, wd = len(narr.split()), len(dial.split())
    r = dict(kata=len(re.sub(r"</?em>", "", teks).split()),
             seperti=per(len(re.findall(r"\bseperti\b", narr, re.I)), wn),
             lalu=per(len(re.findall(r"\blalu\b", narr, re.I)), wn),
             tag=per(len(TAG.findall(narr)), wn),
             tidakN=per(len(re.findall(r"\btidak\b", narr, re.I)), wn),
             anda=per(len(re.findall(r"\banda\b", dial, re.I)), wd),
             tidakD=per(len(re.findall(r"\btidak\b", dial, re.I)), wd))
    k = p = ak = r3 = ar = 0
    titik = []
    for no, par in baris:
        if not par.strip():
            continue
        n_par = Q.sub(" ", par)
        for nama, rx in LISAN:
            for m in rx.finditer(n_par):
                s0 = max(0, m.start() - 40); titik.append((no, "LISAN " + nama, n_par[s0:m.end() + 40].strip()))
        if Q.search(par) and len(n_par.split()) < 4:
            continue
        if par.strip().startswith("<em>"):
            continue  # paragraf miring utuh = dokumen, surat, catatan; potongan di sana disengaja
        ks = kalimat(n_par)
        sh = [len(x.split()) <= 6 for x in ks]
        aa = [bool(re.match(r"(Aku|Ku)\b", x)) for x in ks]
        k += len(ks); p += sum(sh); ak += sum(aa)
        run = 0
        for i, s in enumerate(sh):
            run = run + 1 if s else 0
            if run == 3:
                r3 += 1
            if run >= 3 and (i + 1 == len(sh) or not sh[i + 1]):
                titik.append((no, f"DERET {run}", " | ".join(ks[i - run + 1:i + 1])))
        ar += sum(1 for i in range(1, len(aa)) if aa[i] and aa[i - 1])
        run = 0
        for i, s in enumerate(aa):
            run = run + 1 if s else 0
            if run >= 3 and (i + 1 == len(aa) or not aa[i + 1]):
                titik.append((no, f"AKU {run}", " | ".join(x[:40] for x in ks[i - run + 1:i + 1])))
        if TAG.search(n_par):
            titik.append((no, "TAG", ""))
        if re.search(r"\blalu\b", n_par, re.I):
            titik.append((no, "LALU", ""))
        if re.search(r"\bseperti\b", n_par, re.I):
            titik.append((no, "SEPERTI", ""))
    r.update(pendek=100 * p / max(k, 1), deret3=100 * r3 / max(k, 1), awalAku=100 * ak / max(k, 1),
             akuruntun=100 * ar / max(k, 1))
    return r, titik


KOL = ["kata", "seperti", "lalu", "tag", "tidakN", "pendek", "deret3", "awalAku", "akuruntun", "anda", "tidakD"]
print("bab  " + " ".join(f"{c:>9}" for c in KOL))
semua, adamasalah = [], False
for f in sorted(B.glob("[0-9]*.txt")):
    if not a <= int(f.stem) <= z:
        continue
    L = f.read_text(encoding="utf-8").split("\n")
    baris = [(i + 2, t) for i, t in enumerate(L[1:])]
    semua += baris
    r, titik = ukur(baris)
    lebih = [c for c, v in BATAS.items() if r[c] > v]
    lis = [t for t in titik if t[1].startswith("LISAN")]
    if lebih or lis:
        adamasalah = True
    sel = []
    for c in KOL:
        v = r[c]; s = f"{v:.1f}" if isinstance(v, float) else str(v)
        sel.append(f"{s + ('>' if c in lebih else ''):>9}")
    print(f"{f.stem}  " + " ".join(sel) + (f"  LISAN {len(lis)}" if lis else ""))
    if RINCI:
        for jenis in ("LISAN", "DERET", "AKU"):
            for no, j, s in titik:
                if j.startswith(jenis):
                    print(f"   L{no} {j}: {s}")
        for jenis in ("TAG", "LALU", "SEPERTI"):
            nos = sorted({no for no, j, _ in titik if j == jenis})
            if nos:
                print(f"   {jenis} baris: {' '.join(map(str, nos))}")
r, _ = ukur(semua)
print("TOTAL " + " ".join(f"{(f'{r[c]:.1f}' if isinstance(r[c], float) else str(r[c])):>9}" for c in KOL))
print("batas:", BATAS)
print("target (median korpus orang pertama):", TARGET)
sys.exit(1 if adamasalah else 0)
