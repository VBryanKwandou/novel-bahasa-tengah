"""cek.py FOLDER_BAB [dari] [sampai] [--min 1500]

Cek bab novel (file NNN.txt, baris pertama = judul) untuk bahasa tengah:
KATA (kurang dari batas minimal), DASH (tanda pisah panjang), AI (frasa khas tulisan mesin),
LISAN (kata gaul/Jakarta), KAKU (kata arkais/terlalu baku), TELAH (terlalu sering),
PENGHUBUNG (sama/pas/terus/tapi/kasih/bilang menumpuk). Keluar dengan kode 1 kalau ada masalah.
--latar-asing: novel berlatar luar negeri; tandai juga LOKAL (istilah khas Indonesia: SMA, SD, ojek,
warung, rupiah, sapaan pak/bu/mas/mbak, dan sebagainya).
KAPITAL: kata kekerabatan (Nenek, Kakek, Ayah, Ibu, Paman, Bibi) yang di novel ini dipakai sebagai nama
(kapital di tengah kalimat minimal 5 kali) tetapi di narasi masih ditulis kecil sebagai acuan ("flat nenek").
DIA-NARASI: "dia" sebagai subjek di narasi (di luar dialog dan <em>); narasi memakai "ia". Posisi objek, sesudah
preposisi, dan kalimat celah ("dia yang ...") tidak ditandai.
IA-DIALOG: "ia" di dalam dialog ("...") di luar <em>; orang berbicara memakai "dia". Kutipan di dalam catatan
<em> tidak ditandai.
DIALOG-KAKU: "mengapa" di dialog, dan "apakah" yang membuka pertanyaan langsung ("Dan apakah kamu ...?",
"Padre, apakah ...?"). Kalimat tak langsung ("dia bertanya apakah ...") baku dan tidak ditandai.
BILANG-NARASI: bilang/kubilang/dibilang di narasi (di luar dialog). PENGHUBUNG dan lint ikut menangkap
bentuk berawalan ku-/kau-/di- ("kubilang", "dikasih"); "terbilang" dan "berbilang" tidak ditandai.
--uji: uji mandiri; jalankan setelah mengubah regex. Setiap detektor harus menyala pada contoh buruk
dan diam pada contoh bersih.
BANDING: perbandingan "lebih tinggi dari(ku)" yang seharusnya "daripada" (PUEBI). "lebih dari dua" dan "lebih jauh
dari rumah" tidak ditandai.
PERSIS: perbandingan yang terpotong, "persis kalimat Mathieu", "persis saat", "persis di"; tulis "persis seperti ..."
atau "tepat saat/di". Pemakaian keterangan ("tahu persis apa", "tidak persis seragam") tidak ditandai.
HURUF-BESAR: teks tertulis berhuruf kapital di narasi di luar <em> (label, papan, kartu, layar: GRUE 7, EXIT);
teks tertulis masuk <em>. Singkatan (IGD, PSP, P3K) dan angka Romawi tidak ditandai.
"""
import re, sys
from pathlib import Path

argv = sys.argv[1:]
ASING = "--latar-asing" in argv
if "--uji" in argv:
    # Uji mandiri: setiap detektor harus menyala pada contoh buruk dan diam pada contoh bersih.
    # Dibuat setelah dua regex (DIALOG-KAKU, BILANG-NARASI) ternyata berisi karakter backspace dan mati diam-diam.
    import os, subprocess, tempfile
    BURUK = ("Bab Uji Buruk\n\nNenek tidur. Aku melihat Nenek. Pagi itu Nenek bangun. Siang itu Nenek makan. "
             "Malam itu Nenek pergi. Kopi untuk Nenek dingin. Aku masuk ke flat nenek dengan kunci lama.\n\n"
             "Dia membuka pintu dan duduk.\n\nAku bilang kepadanya, lalu kubilang lagi.\n\n"
             "\"Mengapa kamu datang? Dan apakah kamu melihatnya?\"\n\n\"Ia sudah pergi,\" kataku.\n\n"
             "Ia lebih tinggi dariku.\n\nAku nggak tahu, dan tatkala itu ada yang tak terucap.\n\n"
             "Ia makan di warung \u2014 tanda pisah.\n\n"
             "Wajahnya persis wajah ibunya. Di pintu tertulis CHAMBRE FROIDE.\n")
    BERSIH = ("Bab Uji Bersih\n\nIa membuka pintu. Jumlahnya terbilang banyak, lebih dari dua.\n\n"
              "\"Dia bertanya apakah kamu sudah makan,\" kataku.\n\n<em>Ia pergi pagi ini.</em>\n\n"
              "Ia tahu persis apa yang terjadi, persis seperti kemarin. Di pintu tertulis <em>EXIT</em>. "
              "IGD penuh sejak abad XIX.\n")
    HARUS = ["DASH", "AI", "LISAN", "KAKU", "LOKAL", "DIALOG-KAKU", "BILANG-NARASI", "DIA-NARASI",
             "IA-DIALOG", "BANDING", "KAPITAL", "PERSIS", "HURUF-BESAR"]
    with tempfile.TemporaryDirectory() as d:
        Path(d, "001.txt").write_text(BURUK, encoding="utf-8")
        Path(d, "002.txt").write_text(BERSIH, encoding="utf-8")
        r = subprocess.run([sys.executable, __file__, d, "1", "2", "--latar-asing", "--min", "1"],
                           capture_output=True, text=True, encoding="utf-8",
                           env=dict(os.environ, PYTHONIOENCODING="utf-8"))
    baris = {l.split()[0]: l for l in r.stdout.splitlines() if l[:3].isdigit()}
    nyala = {x.split()[0] for x in baris.get("001", "|").split("|", 1)[1].split(" ; ") if x.strip()}
    hilang = [h for h in HARUS if h not in nyala]
    salah = baris.get("002")
    print("uji contoh buruk:", "semua detektor menyala" if not hilang else f"TIDAK MENYALA {hilang}")
    print("uji contoh bersih:", "bersih" if not salah else f"SALAH TANDA {salah}")
    sys.exit(1 if hilang or salah else 0)
argv = [x for x in argv if x != "--latar-asing"]
LOKAL = re.compile(r"\b(SMA|SMP|SD|SMK|ojek|warung|rupiah|KTP|angkot|mbak|nasi goreng|sambal|Jakarta|Indonesia)\b|\b(?:Pak|Bu|Mas|Kak)\s+[A-Z]")
MIN = 1500
if "--min" in argv:
    k = argv.index("--min"); MIN = int(argv[k + 1]); del argv[k:k + 2]
if not argv:
    sys.exit(__doc__)
B = Path(argv[0])
a = int(argv[1]) if len(argv) > 1 else 1
z = int(argv[2]) if len(argv) > 2 else 9999

LISAN = re.compile(r"\b(nggak|ngga|enggak|gak|udah|udahan|banget|kayak|kayaknya|aja|doang|emang|gitu|gini|gimana|bikin\w*|kelar|ngapain|sih|dong|deh|kok|nih|tuh|bener|beneran|gede|bareng|soalnya|makanya|lagian|barusan|nemu|nyari|ketemu|ngomong\w*|ngerti|mikir\w*|inget|seneng|capek|cape|abis|dateng|liat\w*|nungguin|cuma|kalo|ngeliat\w*|ngelihat\w*|nyopot\w*|copot\w*|bego|mampus)\b", re.I)
INV = re.compile(r"\b(?:nunggu\w*|duluan|pakein|di(?!ngin)\w{3,}(?:hin|kin|sin|pin|rin|nin|lin|tin|bin|win))\b", re.I)
PENGHUBUNG = re.compile(r"\b(sama|pas|terus|tapi|(?:ku|kau|di)?kasih|(?:ku|kau|di)?bilang\w*)\b", re.I)
NGNY = re.compile(r"(?<![-\w])(?:ng|ny)\w+", re.I)
NGOK = set("nyaris nyata nyatanya nyawa nyala nyalanya nyalakan nyaman nyamannya nyanyi nyanyian nyanyiannya nyanyikan nyanyianku nyonya nyamuk nyeri nyerinya nyenyak nyali nyalinya nyiur ngeri ngerinya ngilu ngarai nganga ngengat".split())
KAKU = re.compile(r"\b(tatkala|engkau|dikau|nan|adapun|hendak(?:lah)?|menyantap|bersantap|sesungguhnya|niscaya|sekonyong-konyong)\b", re.I)
AI = re.compile(r"tak terucap|menggantung di udara|tanpa sadar menahan napas|sesuatu dalam diriku berubah|bagaikan permadani|seolah dunia berhenti|waktu seakan berhenti|di saat itu juga", re.I)
DASH = re.compile("[—–―]|--+")
BAKU = {}
_csv = Path(__file__).resolve().parent.parent / "data" / "baku-terpilih.csv"
for _l in (_csv.read_text(encoding="utf-8").splitlines()[1:] if _csv.exists() else []):
    _a, _b, _c = _l.split(";", 2)
    if _a != _b: BAKU[_a] = _b
TANAH_LIAT = re.compile(r"\btanah\s+liat\w*", re.I)
_PRED = r"(?:me\w+|ber\w+|ter\w+|di\w{3,}|tahu|ingin|mau|bisa|dapat|akan|sudah|telah|tidak|tak|masih|hanya|pernah|sedang|baru|kembali|pergi|datang|pulang|duduk|berdiri|diam|lupa|ingat|suka|sadar|harus|perlu|boleh|juga|pun|selalu|sering|langsung|lalu|segera|mulai|tetap|memang|bahkan|lebih)\b"
_KONJ = r"(?:dan|tetapi|lalu|kemudian|karena|ketika|saat|sementara|bahwa|kalau|jika|sebelum|setelah|sesudah|sampai|seolah|seakan|meskipun|walaupun|sehingga|supaya|agar|begitu|waktu|selama|sejak|hingga|namun|bila|apabila|atau)"
_OBJ = re.compile(r"\b(?:kepada|dengan|untuk|dari|pada|oleh|tentang|bersama|daripada|antara|ke|di|bagi|terhadap|atas|tanpa|melihat|memandang|menatap|mengenal|memeluk|mencium|menunggu|membantu|mengikuti|memanggil|menyuruh|meninggalkan|membiarkan|mendengar|menyentuh|mengajak|menolong|membawa|mengantar|menemani|mendorong|menarik|memberi|memukul|menyayangi|mencintai|membenci|merindukan|mempercayai|percaya|mengira|menganggap|bukan|selain|seperti|ketimbang|adalah|ialah|yaitu|ingin|\w*rasakan|melainkan)\s+$", re.I)

def dia_narasi(teks):
    t = re.sub(r"<em>.*?</em>", "", teks, flags=re.S)
    t = re.sub(r'"[^"]*"', '""', t)
    out = []
    for m in re.finditer(r"\b[Dd]ia\b(?!lah)", t):
        pre = t[max(0, m.start() - 25):m.start()]; post = t[m.end():m.end() + 30]
        if _OBJ.search(pre) or re.match(r"\s+(?:yang|di)\b|[.?!]", post):
            continue
        if re.search(r"(?:^|[.,;:!?\"]\s*|\b" + _KONJ + r"\s)$", pre, re.I) or re.match(r"\s+" + _PRED, post):
            out.append((pre[-15:] + m.group(0) + post[:12]).replace("\n", " "))
    return out

def dialog_kaku(kutipan):
    """"mengapa" di dialog, dan "apakah" yang membuka pertanyaan langsung ("Apakah kamu...?",
    "Dan apakah...?", "Padre, apakah...?"). "Bertanya apakah..." (kalimat tak langsung) itu baku dan
    tidak ditandai."""
    out = []
    for q in kutipan:
        out += [m.group(0) for m in re.finditer(r"\bmengapa\b", q, re.I)]
        for s in re.split(r"(?<=[.!?])\s+", q):
            s = s.strip()
            if s.endswith("?") and re.match(r"(?:(?:dan|lalu|jadi|tetapi)\s+|[^,]{1,30},\s+)?apakah\b", s, re.I):
                out.append(s[:40])
    return out


def ia_dialog(teks):
    t = re.sub(r"<em>.*?</em>", "", teks, flags=re.S)
    out = []
    for q in re.findall(r'"([^"\n]*)"', t):
        for m in re.finditer(r"\b[Ii]a\b", q):
            out.append(q[max(0, m.start() - 15):m.end() + 12])
    return out

BANDING = re.compile(r"\blebih (?!jauh\b)[a-z]+ dari(?:ku|mu|nya)?\b")
KERABAT = ("nenek", "kakek", "ayah", "ibu", "paman", "bibi")
SKIP_SEBELUM = set("seorang sang para si punya atau dan sebagai satu dua tiga empat lima enam tujuh delapan sembilan sepuluh beberapa banyak semua setiap tiap pihak selalu untuk seperti bak mirip perempuan nama".split())
SKIP_SESUDAH = set("saya kami kita mereka kamu itu ini lain kandung tiri angkat baptis baptisnya yang di dari dan atau ke tingkat ipar iparnya perempuan jari jarinya".split())
_hit = {}
for _g in B.glob("[0-9]*.txt"):
    _t = re.sub(r'"[^"]*"', '""', _g.read_text(encoding="utf-8"))
    for _w in KERABAT:
        _hit[_w] = _hit.get(_w, 0) + len(re.findall(r"[a-z,] " + _w.capitalize() + r"\b", _t))
KAPITAL_DIPAKAI = sorted(w for w, c in _hit.items() if c >= 5)

def kapital_kecil(narr):
    out = []
    for w in KAPITAL_DIPAKAI:
        for m in re.finditer(r"(?<![-\w])" + w + r"(?![-\w])", narr):
            sebelum = re.findall(r"(\w+)\W*$", narr[max(0, m.start() - 25):m.start()])
            sesudah = re.match(r"\s+(\w[\w-]*)", narr[m.end():m.end() + 25])
            if sebelum and sebelum[-1].lower() in SKIP_SEBELUM: continue
            if sesudah and (sesudah.group(1)[0].isupper() or sesudah.group(1).lower() in SKIP_SESUDAH): continue
            out.append(narr[max(0, m.start() - 18):m.end() + 6].replace("\n", " "))
    return out

PERSIS_OK_SESUDAH = set("seperti sama serupa apa siapa seberapa bagaimana kapan berapa mengapa kenapa letaknya setiap begitu sekali demikian".split())
PERSIS_OK_SEBELUM = set("tahu tahunya ingat mengerti paham mengetahui hafal menghafal tidak tak kurang belum sama".split())

def persis_potong(teks):
    out = []
    for m in re.finditer(r"\bpersis\s+([\w-]+)", teks, re.I):
        sebelum = re.findall(r"(\w+)\W*$", teks[max(0, m.start() - 25):m.start()])
        if m.group(1).lower() in PERSIS_OK_SESUDAH: continue
        if sebelum and sebelum[-1].lower() in PERSIS_OK_SEBELUM: continue
        out.append(m.group(0))
    return out

SINGKATAN = set("IGD UGD ICU IGPN SAMU PSP GNR XRF P3K SIM MSC RJP EKG DNA ATM PIN SMS MRI CCTV GPS USB PDF SUV RER TGV SNCF PSG HIV BMW".split())

def huruf_besar(mentah):
    t = re.sub(r"<em>.*?</em>", "", mentah, flags=re.S)
    t = re.sub(r'"[^"]*"', '""', t)
    out = []
    for m in re.finditer(r"(?<![\w-])[A-ZÀ-Ý][A-ZÀ-Ý0-9'’]{2,}(?:[ ,.-]+[A-ZÀ-Ý0-9][A-ZÀ-Ý0-9'’]*)*(?!\w)", t):
        toks = re.findall(r"[A-ZÀ-Ý0-9'’]+", m.group(0))
        if all(x in SINGKATAN or len(x) < 3 or x.isdigit() or re.fullmatch(r"[IVXLCDM]+", x) for x in toks): continue
        out.append(m.group(0).strip(" ,.-")[:40])
    return out

SLOP_ID = re.compile(r"hiruk.?pikuk|lebih dari sekadar|menyelami|bersemayam|tak pelak|tak ayal|\bdimana\b|seiring berjalannya waktu|tidak dapat dipungkiri|saksi bisu|beresonansi|menggantung di udara", re.I)
bad = tot = n = 0
for f in sorted(B.glob("[0-9]*.txt")):
    i = int(f.stem)
    if not a <= i <= z:
        continue
    s = f.read_text(encoding="utf-8")
    L = s.split("\n", 1)
    body = re.sub(r"</?em>", "", L[1] if len(L) > 1 else "")
    bodyl = TANAH_LIAT.sub("tanah", body)
    w = len(body.split()); tot += w; n += 1
    telah = len(re.findall(r"\btelah\b", body, re.I))
    p = []
    if w < MIN: p.append(f"KATA {w}")
    if DASH.search(s): p.append("DASH")
    if m := AI.findall(s): p.append(f"AI {m[:4]}")
    sl = LISAN.findall(bodyl) + INV.findall(body) + [x for x in NGNY.findall(body) if len(x) > 3 and x.lower() not in NGOK and re.sub("(nya|ku|mu|lah)$", "", x.lower()) not in NGOK]
    if sl: p.append(f"LISAN {len(sl)} {sorted(set(x.lower() for x in sl))[:8]}")
    if m := KAKU.findall(body): p.append(f"KAKU {len(m)} {sorted(set(x.lower() for x in m))[:6]}")
    bk = [x for x in re.findall(r"[a-z]+", body.lower()) if x in BAKU]
    if bk: p.append(f"EJAAN {len(bk)} {sorted(set(x + '>' + BAKU[x] for x in bk))[:6]}")
    if ASING and (m := LOKAL.findall(s)): p.append(f"LOKAL {len(m)} {sorted(set(m))[:6]}")
    if telah > 8: p.append(f"TELAH {telah}")
    narr = re.sub(r'"[^"]*"', '""', body)
    dial = " ".join(re.findall(r'"([^"]*)"', body))
    if m := dialog_kaku(re.findall(r'"([^"]*)"', body)): p.append(f"DIALOG-KAKU {len(m)} {m[:3]} (kenapa; buang Apakah di awal pertanyaan)")
    if m := re.findall(r"\b(?:ku|kau|di)?bilang\w*", narr, re.I): p.append(f"BILANG-NARASI {len(m)} (di luar dialog pakai berkata)")
    if m := dia_narasi(L[1] if len(L) > 1 else ""): p.append(f"DIA-NARASI {len(m)} {m[:3]} (narasi memakai ia)")
    if m := ia_dialog(L[1] if len(L) > 1 else ""): p.append(f"IA-DIALOG {len(m)} {m[:3]} (dialog memakai dia)")
    if m := BANDING.findall(body): p.append(f"BANDING {len(m)} (lebih ... daripada, bukan dari)")
    if m := kapital_kecil(narr): p.append(f"KAPITAL {len(m)} {m[:3]} (kata kekerabatan sebagai acuan ditulis kapital, PUEBI)")
    if m := persis_potong(body): p.append(f"PERSIS {len(m)} {m[:3]} (persis seperti ..., tepat saat/di)")
    if m := huruf_besar(L[1] if len(L) > 1 else ""): p.append(f"HURUF-BESAR {len(m)} {m[:3]} (teks tertulis masuk <em>)")
    if m := SLOP_ID.findall(body): p.append(f"SLOP {sorted(set(x.lower() for x in m))[:5]}")
    ph = PENGHUBUNG.findall(body)
    if len(ph) > 25: p.append(f"PENGHUBUNG {len(ph)} (cek sama/pas/terus/tapi)")
    if p:
        bad += 1
        print(f.stem, L[0].strip(), "|", " ; ".join(p))
print(f"bab {n} kata {tot} bermasalah {bad}")
sys.exit(1 if bad else 0)
