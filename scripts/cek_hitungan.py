#!/usr/bin/env python3
"""Hitung ulang setiap persamaan di materi.

    python3 scripts/cek_hitungan.py                      semua bab yang ditulis dari naskah .md
    python3 scripts/cek_hitungan.py "Kelas8/Matematika"  bab yang alamatnya memuat teks ini
    python3 scripts/cek_hitungan.py --rinci ...          tampilkan juga yang tidak bisa dipastikan

Yang dihitung: rumus LaTeX dengan =, ≈, <, >, ≤, ≥, atau ≠, misalnya 5^4 \\times 5^2 = 5^6 atau
72 \\text{ km/jam} = 20 \\text{ m/s}. Huruf diisi angka acak; kalau kedua ruas tidak selalu sama
(misalnya 2x = x + 4, yang hanya benar untuk satu nilai x), rumusnya masuk daftar "perlu dilihat".
Lambang yang diberi nilai atau rumus (a = \\Sigma F / m) dihitung sebagai "definisi": yang diperiksa ruas-ruas angkanya.
Kunci cek pemahaman dan jawaban contoh harus muncul di pembahasannya. Hasil pembulatan ditulis dengan ≈.
Rumus yang memang sengaja salah ditaruh di kolom tabel berjudul "Salah" atau diikuti kata "salah".
Kode keluar 1 bila ada hitungan yang keliru.
"""
import json
import math
import random
import re
import sys
from pathlib import Path

AKAR = Path(__file__).resolve().parent.parent
RUMUS = re.compile(r"\\\((.+?)\\\)|\\\[(.+?)\\\]", re.S)

SATUAN = {
    "m": 1, "km": 1e3, "hm": 1e2, "dam": 10, "dm": .1, "cm": .01, "mm": 1e-3, "μm": 1e-6, "µm": 1e-6, "nm": 1e-9,
    "s": 1, "detik": 1, "sekon": 1, "ms": 1e-3, "menit": 60, "jam": 3600, "hari": 86400,
    "kg": 1, "g": 1e-3, "gram": 1e-3, "mg": 1e-6, "ons": .1, "kuintal": 100, "ton": 1000,
    "N": 1, "kN": 1e3, "J": 1, "kJ": 1e3, "MJ": 1e6, "W": 1, "kW": 1e3, "MW": 1e6, "Pa": 1, "kPa": 1e3, "Hz": 1, "kHz": 1e3, "MHz": 1e6,
    "V": 1, "A": 1, "mA": 1e-3, "Ω": 1, "C": 1, "K": 1, "L": 1e-3, "mL": 1e-6, "liter": 1e-3,
    "B": 1, "byte": 1, "KB": 2**10, "MB": 2**20, "GB": 2**30, "TB": 2**40, "%": .01,
}
FUNGSI = {"sin": math.sin, "cos": math.cos, "tan": math.tan, "ln": math.log, "log": math.log10}
YUNANI = set("alpha beta gamma delta epsilon theta lambda mu rho sigma tau phi omega Delta Sigma Omega eta varepsilon ell".split())
LEWAT = {"left", "right", "displaystyle", "textstyle", ",", ";", "!", " ", ":", "big", "Big", "bigl", "bigr", "limits"}
HUBUNG = {"=": "=", "<": "<", ">": ">", "lt": "<", "gt": ">", "le": "≤", "leq": "≤", "leqslant": "≤", "ge": "≥", "geq": "≥", "geqslant": "≥",
          "approx": "≈", "ne": "≠", "neq": "≠"}
PISAH = {"quad", "qquad", "implies", "Rightarrow", "Leftrightarrow", "iff", "to", "rightarrow", "longrightarrow", "Longrightarrow", ",,", "\\\\", "&"}
KALI = {"times", "cdot", "ast"}
TOKEN = re.compile(r"\\text\{([^{}]*)\}|\\(?:mathrm|operatorname)\{([^{}]*)\}|\\([a-zA-Z]+|[^a-zA-Z])|(\d+(?:\.\d{3})+(?!\d)(?:\{,\}\d+)?|\d+(?:\{,\}\d+)?)|(\S)")


class TakBisa(Exception):
    """Rumusnya memuat sesuatu yang tidak dihitung skrip ini."""


def pecah(tex):
    hasil, i = [], 0
    while i < len(tex):
        if tex[i].isspace():
            i += 1
            continue
        m = TOKEN.match(tex, i)
        teks, nama, perintah, angka, huruf = m.groups()
        i = m.end()
        if teks is not None or nama is not None:
            t = (teks if teks is not None else nama).strip()
            if t:
                hasil.append(("satuan", t))
        elif perintah is not None:
            if perintah in LEWAT:
                continue
            hasil.append(("hubung", HUBUNG[perintah]) if perintah in HUBUNG else ("pisah", perintah) if perintah in PISAH else ("perintah", perintah))
        elif angka is not None:
            hasil.append(("angka", float(angka.replace(".", "").replace("{,}", ".")), len(angka.partition("{,}")[2])))
        elif huruf in HUBUNG:
            hasil.append(("hubung", HUBUNG[huruf]))
        elif huruf == ",":
            hasil.append(("pisah", ","))
        else:
            hasil.append(("huruf", huruf))
    return hasil


class Hitung:
    """Penghitung satu ruas. nilai: isi huruf, dipakai bersama semua ruas satu rumus."""

    def __init__(self, token, nilai, tanpa_satuan=False):
        self.t, self.i, self.nilai, self.berhuruf = token, 0, nilai, False
        self.bersatuan, self.tanpa_satuan = False, tanpa_satuan

    def lihat(self, *isi):
        return self.i < len(self.t) and self.t[self.i][1] in isi and self.t[self.i][0] in ("huruf", "perintah")

    def ambil(self, isi):
        if not self.lihat(isi):
            raise TakBisa(isi)
        self.i += 1

    def semua(self):
        if not self.t:
            raise TakBisa("kosong")
        v = self.jumlah()
        if self.i < len(self.t):
            raise TakBisa(str(self.t[self.i][1]))
        return v

    def jumlah(self):
        v = 0
        tanda = 1
        while self.lihat("+", "-", "−"):
            tanda = -tanda if self.t[self.i][1] != "+" else tanda
            self.i += 1
        v = tanda * self.kali()
        while self.lihat("+", "-", "−"):
            kurang = self.t[self.i][1] != "+"
            self.i += 1
            while self.lihat("-", "−"):
                kurang = not kurang
                self.i += 1
            v += -self.kali() if kurang else self.kali()
        return v

    def kali(self):
        v = self.pangkat()
        while self.i < len(self.t):
            jenis, isi = self.t[self.i][:2]
            if jenis == "perintah" and isi in KALI:
                self.i += 1
                tanda = 1
                while self.lihat("-", "−"):
                    tanda = -tanda
                    self.i += 1
                v *= tanda * self.pangkat()
            elif isi in (":", "/", "div") and jenis in ("huruf", "perintah"):
                self.i += 1
                v /= self.pangkat()
            elif isi in ("+", "-", "−", ")", "]", "}", "|") and jenis == "huruf":
                break
            else:                                  # perkalian tanpa tanda: 3x, 2(4), 5\sqrt2
                v *= self.pangkat()
        return v

    def pangkat(self):
        v = self.dasar()
        while self.lihat("^", "!"):
            tanda = self.t[self.i][1]
            self.i += 1
            if tanda == "!":
                v = math.factorial(int(v))
            elif self.lihat("circ"):
                self.i += 1
                if self.i < len(self.t) and self.t[self.i][0] == "satuan":
                    raise TakBisa("suhu")
                v = math.radians(v)
            else:
                p = self.isi()
                if v < 0 and abs(p - round(p)) > 1e-12:
                    raise TakBisa("pangkat pecahan dari bilangan negatif")
                v = v ** (round(p) if abs(p - round(p)) < 1e-12 else p)
        return v

    def isi(self):
        """{...} atau satu lambang setelah ^, \\frac, dan \\sqrt."""
        if self.lihat("{"):
            self.i += 1
            v = self.jumlah()
            self.ambil("}")
            return v
        if self.t[self.i][0] == "angka":           # \frac12 dan 2^10 hanya mengambil satu angka
            a = self.t[self.i][1]
            s = str(int(a)) if a == int(a) else None
            if s and len(s) > 1:
                self.t[self.i] = ("angka", float(s[1:]))
                return float(s[0])
            self.i += 1
            return a
        return self.dasar()

    def bawah(self):
        """Isi indeks bawah sebagai nama: x_1, v_{awal}."""
        if not self.lihat("_"):
            return ""
        self.i += 1
        if not self.lihat("{"):
            self.i += 1
            return "_" + str(self.t[self.i - 1][1])
        n, nama = 0, "_"
        while True:
            x = self.t[self.i][1]
            n += (x == "{") - (x == "}")
            nama += str(x)
            self.i += 1
            if n == 0:
                return nama

    def huruf(self, nama):
        self.berhuruf = True
        return self.nilai.setdefault(nama, random.uniform(1.2, 3.8))

    def dasar(self):
        if self.i >= len(self.t):
            raise TakBisa("ujung rumus")
        jenis, x = self.t[self.i][:2]
        self.i += 1
        if jenis == "angka":
            return x + self.campuran() if x == int(x) else x
        if jenis == "satuan":
            return self.satuan(x)
        if jenis == "huruf":
            if x in "([":
                v = self.jumlah()
                self.ambil(")" if x == "(" else "]")
                return v
            if x == "{":
                v = self.jumlah()
                self.ambil("}")
                return v
            if x == "|":
                v = self.jumlah()
                self.ambil("|")
                return abs(v)
            if x.isalpha():
                return self.huruf(x + self.bawah())
            raise TakBisa(x)
        if x in ("frac", "dfrac", "tfrac"):
            a = self.isi()
            return a / self.isi()
        if x == "sqrt":
            n = 2
            if self.lihat("["):
                self.i += 1
                n = self.jumlah()
                self.ambil("]")
            v = self.isi()
            if v < 0 and int(n) % 2 == 0:
                raise TakBisa("akar bilangan negatif")
            return math.copysign(abs(v) ** (1 / n), v)
        if x == "pi":
            return math.pi
        if x == "%":
            return .01
        if x in FUNGSI:
            alas = None
            if x == "log" and self.lihat("_"):
                self.i += 1
                alas = self.isi()
            if self.lihat("^"):
                raise TakBisa("pangkat fungsi")
            v = self.pangkat()
            return math.log(v) / math.log(alas) if alas else FUNGSI[x](v)
        if x in YUNANI:
            return self.huruf(x + self.bawah())
        raise TakBisa("\\" + x)

    def campuran(self):
        """Pecahan setelah bilangan bulat: 1\\frac18 = 1 + 1/8 (tetapi 4\\frac{x}{2} tetap perkalian)."""
        if not self.lihat("frac", "dfrac", "tfrac"):
            return 0
        token, awal, huruf = list(self.t), self.i, self.berhuruf
        self.i += 1
        try:
            a, b = self.isi(), self.isi()
            polos = all(t[0] == "angka" or t[1] in ("{", "}") for t in token[awal + 1:self.i])
            if polos and 0 < a < b:
                return a / b
        except TakBisa:
            pass
        self.t, self.i, self.berhuruf = token, awal, huruf
        return 0

    def satuan(self, nama):
        """Nilai satuan dalam satuan pokoknya; pangkat setelahnya hanya milik satuan terakhir (g/cm^3)."""
        self.bersatuan, v, f, bagi = True, 1, 1, False
        for i, bagian in enumerate(re.split(r"/", nama)):
            for t in re.split(r"[ .·]", bagian):
                m = re.fullmatch(r"(.+?)([²³])?", t)
                if not m:
                    continue
                if m[1] not in SATUAN and not re.fullmatch(r"[^\W\d]+", m[1]):
                    raise TakBisa(nama)
                f = SATUAN[m[1]] if m[1] in SATUAN else self.huruf("satuan " + m[1])
                f, bagi = f ** {"²": 2, "³": 3}.get(m[2], 1), i > 0
                v = v / f if bagi else v * f
        if self.lihat("^"):
            self.i += 1
            p = self.isi() - 1
            v = v / f ** p if bagi else v * f ** p
        return 1 if self.tanpa_satuan else v


def belah(token):
    """Rumus → daftar pernyataan; pernyataan = [ruas, hubungan, ruas, ...]."""
    hasil, kini, ruas, dalam = [], [], [], 0

    def tutup():
        nonlocal kini, ruas
        if kini or ruas:
            hasil.append(kini + [ruas])
        kini, ruas = [], []
    for t in token:
        if t[0] == "huruf":
            dalam += (t[1] in "([{") - (t[1] in ")]}")
        if t[0] == "pisah" and dalam <= 0:
            tutup()
        elif t[0] == "hubung" and dalam <= 0:
            kini += [ruas, t[1]]
            ruas = []
        else:
            ruas.append(t)
    tutup()
    return hasil


def longgar(ruas):
    """Ketelitian relatif bilangan hasil pembulatan: setengah satuan dari angka penting terakhirnya.
    2,24 → 0,005/2,24; 1,5 × 10^8 → 0,05/1,5; 400 → 50/400. Bentuk hitung lain: 0,5%."""
    ruas = [t for t in ruas if t[0] != "satuan"]
    if not ruas or ruas[0][0] != "angka" or not ruas[0][1] or len(ruas) > 1 and not (ruas[1][1] == "times" and ruas[2][1] == 10):
        return .005
    angka, koma = ruas[0][1], ruas[0][2]
    if not koma:
        while angka % 10 ** (1 - koma) == 0:
            koma -= 1
    return .5 * 10 ** -koma / angka


def cocok(a, h, b, ruas=((), ())):
    skala = max(abs(a), abs(b), 1e-300)
    beda = abs(a - b)
    if h == "=":
        return beda <= 1e-9 * skala + 1e-13 * (min(abs(a), abs(b)) == 0)      # cos 90° = 0 di komputer 6e-17
    if h == "≠":
        return beda > 1e-9 * skala
    if h == "≈":
        batas = [longgar(r) for r in ruas]
        return beda <= (max([x for x in batas if x != .005], default=.005) + 1e-9) * skala
    return {"<": a < b, ">": a > b, "≤": a <= b + 1e-9 * skala, "≥": a >= b - 1e-9 * skala}[h]


def lambang(ruas):
    """Ruas yang isinya satu lambang saja: a, v_0, \\Sigma F, f(x), F_{\\text{aksi}}, \\text{kelajuan}."""
    isi = "".join(str(t[1]) if len(str(t[1])) == 1 and t[0] == "huruf" else {"angka": "0", "satuan": "s", "perintah": "p"}.get(t[0], "?")
                  for t in ruas if t[1] not in ("Sigma", "Delta"))
    if ruas and ruas[0][0] == "satuan" and ruas[0][1] in SATUAN or ruas and ruas[0][0] == "perintah" and ruas[0][1] not in YUNANI:
        return False
    return bool(re.fullmatch(r"[^\W\d](_(.|\{[^{}]*\}))?(\([^\W\d]\))?", isi))


def nilai(ruas, huruf, tanpa_satuan=False):
    """(nilai, memuat huruf?, bersatuan?) atau None bila tidak bisa dihitung."""
    h = Hitung(list(ruas), huruf, tanpa_satuan)
    try:
        return float(h.semua()), h.berhuruf, h.bersatuan
    except (TakBisa, ZeroDivisionError, OverflowError, ValueError, TypeError, IndexError):
        return None


def periksa(tex):
    """Daftar hasil tiap hubungan di satu rumus: 'benar', 'salah', 'beda' (memuat huruf dan tidak selalu sama),
    'definisi' (lambang = ...), atau 'lihat' (tidak bisa dihitung)."""
    hasil = []
    for p in belah(pecah(tex)):
        ruas, hubung = p[0::2], p[1::2]
        coba = [(huruf, [nilai(r, huruf) for r in ruas]) for huruf in ({}, {}, {})]

        def sama(i, h, j):
            for huruf, v in coba:
                a, b = v[i], v[j]
                if a and b and a[2] != b[2]:       # satuan hanya ditulis di hasil akhir: bandingkan angkanya
                    a, b = nilai(ruas[i], huruf, True), nilai(ruas[j], huruf, True)
                if not a or not b or not cocok(a[0], h, b[0], (ruas[i], ruas[j])):
                    return False
            return True
        kini = coba[0][1]
        angka = [i for i, x in enumerate(kini) if x and not x[1]]
        # ruas tanpa huruf dibandingkan satu sama lain, walaupun ruas di antaranya memuat huruf
        for i, j in zip(angka, angka[1:]):
            h = hubung[i:j]
            jenis = "≈" if "≈" in h else h[0] if len(set(h)) == 1 else None
            if jenis:
                hasil.append("benar" if sama(i, jenis, j) else "salah")
        for i, h in enumerate(hubung):
            if i == 0 and h in "=≈" and lambang(ruas[0]):
                hasil.append("definisi")
            elif i == 1 and len(angka) > 1 and hasil[-1:] == ["definisi"] and kini[1] and kini[1][1]:     # m = w/g = 45/10 = 4,5
                hasil.append("definisi")
            elif not (kini[i] and kini[i + 1]):
                hasil.append("lihat")
            elif kini[i][1] or kini[i + 1][1]:
                # x < 10 bisa benar untuk sebagian nilai saja, jadi pertidaksamaan berhuruf tidak dipastikan dengan nilai acak
                hasil.append("lihat" if h in "<>≤≥" else "benar" if sama(i, h, i + 1) else "beda")
    return hasil


def nilai_ruas(tex, huruf):
    """Nilai semua ruas di satu rumus, dengan isi huruf yang sama dan tanpa satuan."""
    for p in belah(pecah(tex)):
        yield from (v[0] for v in (nilai(r, huruf, True) for r in p[0::2]) if v)


def polos(tex):
    return tex.replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")


def rumus_di(html):
    return [polos(m[1] or m[2]) for m in RUMUS.finditer(html or "")]


def periksa_kunci(b):
    """Cek pemahaman dan contoh: jawabannya harus muncul di pembahasan, dan hanya satu pilihan yang bernilai sama.
    Hasil: '' bila cocok, None bila tidak bisa dihitung, atau pesan."""
    huruf = {}

    def satu(html):
        """Nilai jawaban yang berupa satu bentuk hitung; persamaan atau kalimat tidak dibandingkan."""
        t, sisa = rumus_di(html), polos(re.sub(r"</?[a-z][^>]*>|&nbsp;", " ", RUMUS.sub(" ", html)))
        if len(t) != 1 or not re.fullmatch(r"\s*(sekitar)?\s*[a-zA-Z°/%²³]{0,9}\s*\.?\s*", sisa):
            return None
        p = belah(pecah(t[0]))
        v = list(nilai_ruas(t[0], huruf))
        return v[0] if len(p) == 1 and len(p[0]) == 1 and v else None
    if b.get("type") == "check":
        pilihan = {k: satu(v) for k, v in b.get("options", {}).items()}
        benar, bahas = pilihan.get(b.get("answer")), [b.get("explanation", ""), b.get("question", "")]
        if benar is None:
            return None
        kembar = [k for k, v in pilihan.items() if k != b["answer"] and v is not None and cocok(v, "=", benar)]
        if kembar and not re.search(r"bentuk|sederhana|dikalikan|senilai", b.get("question", ""), re.I):     # di soal bentuk, nilainya memang sama
            return f"pilihan {b['answer']} dan {', '.join(kembar)} bernilai sama"
    elif b.get("type") == "example" and b.get("answer"):
        benar, bahas = satu(b["answer"]), b.get("steps", [])
        if benar is None:
            return None
    else:
        return None
    ada = [v for h in bahas for t in rumus_di(h) for v in nilai_ruas(t, huruf)]
    return "" if any(cocok(v, "=", benar) for v in ada) else "jawabannya tidak muncul di pembahasan"


def teks(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, dict):
        for k, v in x.items():
            if k not in ("src", "id", "type", "svg"):
                yield from teks(v)
    elif isinstance(x, list):
        for v in x:
            yield from teks(v)


def kolom_salah(html):
    """Isi sel di kolom tabel yang berjudul 'Salah'."""
    for tabel in re.findall(r"<table.*?</table>", html, re.S):
        baris = [re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", b, re.S) for b in re.findall(r"<tr.*?</tr>", tabel, re.S)]
        judul = [re.sub(r"<[^>]*>", "", s).strip().lower() for s in baris[0]] if baris else []
        for i, j in enumerate(judul):
            if j == "salah":
                yield from (b[i] for b in baris[1:] if i < len(b))


def main():
    rinci = "--rinci" in sys.argv
    cari = [a.replace("\\", "/") for a in sys.argv[1:] if not a.startswith("--")]
    random.seed(8)
    jumlah, keluar = {"benar": 0, "salah": 0, "lihat": 0, "definisi": 0}, []
    for p in sorted(AKAR.glob("materi/**/bab.json")):
        alamat = p.parent.relative_to(AKAR / "materi").as_posix()
        if not (any(c in alamat for c in cari) if cari else (p.parent / "bab.md").exists()):
            continue

        def catat(hasil, tempat, isi):
            jumlah[hasil] += 1
            if hasil == "salah" or rinci and hasil == "lihat":
                keluar.append(f"{'SALAH' if hasil == 'salah' else 'lihat'}  {alamat} · {tempat}\n       {isi.strip()}")
        for L in json.loads(p.read_text(encoding="utf-8")).get("lessons", []):
            for b in L.get("blocks", []):
                # soal ketiga di contoh bertahap diperiksa seperti contoh: jawabannya harus muncul di pembahasannya
                tahap = [{"type": "example", "question": t["question"], "steps": [t.get("bahas", "")],
                          "answer": "\\(" + t["jawab"].split("|")[0].strip().replace(",", "{,}") + "\\)"} for t in b.get("tahap", []) if t.get("jawab")]
                for x in [b, *tahap]:
                    pesan = periksa_kunci(x)
                    if pesan is not None:
                        catat("salah" if "sama" in pesan else "lihat" if pesan else "benar", L["id"], f"{pesan}: {x.get('question', '')[:110]}")
            jebakan = {x["salah"] for b in L.get("blocks", []) if b.get("type") == "jebakan" for x in b["items"]}
            for t in teks(L.get("blocks", [])):
                sengaja = {m.group(0) for sel in kolom_salah(t) for m in RUMUS.finditer(sel)}
                for m in RUMUS.finditer(t):
                    keliru = t in jebakan or m.group(0) in sengaja or re.match(r"[^.<]{0,20}\b(salah|keliru)\b", t[m.end():])
                    for hasil in periksa(polos(m[1] or m[2])):
                        if keliru:
                            hasil = {"salah": "benar", "beda": "benar", "benar": "salah"}.get(hasil, hasil)
                        catat("lihat" if hasil == "beda" else hasil, L["id"], m[1] or m[2])
    print("\n".join(dict.fromkeys(keluar)))
    print(f"{sum(jumlah.values()) - jumlah['definisi']} hitungan: {jumlah['benar']} benar, {jumlah['salah']} salah, {jumlah['lihat']} perlu dilihat"
          + ("" if rinci or not jumlah["lihat"] else " (tampilkan dengan --rinci)") + f". {jumlah['definisi']} definisi lambang tidak dihitung.")
    return 1 if jumlah["salah"] else 0


if __name__ == "__main__":
    sys.exit(main())
