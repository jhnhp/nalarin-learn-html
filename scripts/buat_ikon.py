#!/usr/bin/env python3
"""Menggambar ikon mata pelajaran dan ikon bab.

Jalankan:  python3 scripts/buat_ikon.py

Yang dibuat (jangan diubah langsung):
  assets/ikon.svg   semua gambar, dipakai lewat <use href="assets/ikon.svg#fisika">
  js/ikon.js        aturan memilih ikon dari nama mapel dan judul bab
  css/mapel.css     warna tiap mapel
Semuanya juga ditulis ke Kuis/ dan, kalau repo Kuis ada di sebelah repo ini, ke sana.

Semua ikon digambar di kotak 24 x 24. Garis mengikuti warna teks (currentColor), bidang yang
diisi memakai warna kedua (--i2 di CSS), jadi satu gambar bisa tampil dengan warna mapelnya.

Mapel baru: gambar di MAPEL dan beri warna di WARNA. Bab baru: ikonnya dipilih dari kata di judulnya (ATURAN, yang pertama cocok dipakai). Skrip ini
menyebutkan judul bab yang belum kebagian ikon; tambahkan kata kuncinya, atau gambar ikon baru.
"""
import colorsys
import json
import re
from math import cos, pi, sin
from pathlib import Path

AKAR = Path(__file__).resolve().parent.parent


# ---------- alat gambar ----------
def n(x):
    return f"{round(x, 2) + 0:g}"


def poli(titik, tutup=False):
    return "M" + "L".join(f"{n(x)} {n(y)}" for x, y in titik) + ("z" if tutup else "")


def kurva(f, a, b, langkah=20):
    return poli([(a + (b - a) * i / langkah, f(a + (b - a) * i / langkah)) for i in range(langkah + 1)])


def kutub(x, y, r, derajat):
    return x + r * cos(derajat * pi / 180), y + r * sin(derajat * pi / 180)


def lingkaran(x, y, r):
    return f"M{n(x - r)} {n(y)}a{n(r)} {n(r)} 0 1 0 {n(2 * r)} 0a{n(r)} {n(r)} 0 1 0 {n(-2 * r)} 0z"


def bintang(x, y, luar, dalam, ujung=5):
    return poli([kutub(x, y, luar if i % 2 == 0 else dalam, -90 + i * 180 / ujung) for i in range(2 * ujung)], True)


def segi(x, y, r, sisi, putar=-90):
    return poli([kutub(x, y, r, putar + i * 360 / sisi) for i in range(sisi)], True)


def G(*d):
    """garis"""
    return f'<path d="{"".join(d)}"/>'


def W(*d):
    """bidang berwarna, dengan garis tepi"""
    return f'<path class="w" d="{"".join(d)}"/>'


def B(*d):
    """bidang berwarna, tanpa garis tepi"""
    return f'<path class="b" d="{"".join(d)}"/>'


def T(*titik, r=1.2):
    """titik-titik penuh"""
    return f'<path class="t" d="{"".join(lingkaran(x, y, r) for x, y in titik)}"/>'


SUMBU = "M4 3v17h17"
LABU = "M8 3h8M9.5 3v6L4.1 19a1.4 1.4 0 0 0 1.25 2h13.3a1.4 1.4 0 0 0 1.25-2L14.5 9V3"
GELAS = "M4 4h16M6 4v14.5A2.5 2.5 0 0 0 8.5 21h7a2.5 2.5 0 0 0 2.5-2.5V4"
BUKU = "M12 6.5C10 4.7 6.8 4 2.5 4v14.5c4.3 0 7.5.7 9.5 2.5 2-1.8 5.2-2.5 9.5-2.5V4C17.2 4 14 4.7 12 6.5z"
BALON = "M5 3.5h14A2.5 2.5 0 0 1 21.5 6v9a2.5 2.5 0 0 1-2.5 2.5h-7l-5 4v-4H5A2.5 2.5 0 0 1 2.5 15V6A2.5 2.5 0 0 1 5 3.5z"
PERISAI = "M12 2.5l8 2.8V11c0 5-3.2 8.6-8 10.5C7.2 19.6 4 16 4 11V5.3z"
TETES = "M12 2.5C8 7.5 5.5 11 5.5 14.5a6.5 6.5 0 0 0 13 0C18.5 11 16 7.5 12 2.5z"
DAUN = "M20.5 3.5C11 3.5 4.5 7.5 4.5 14c0 3.6 2.4 5.6 5.6 5.6 6.9 0 10.4-6.8 10.4-16.1z"
AWAN = "M7 20a4.5 4.5 0 0 1-.6-8.96A6 6 0 0 1 17.8 12.2 4 4 0 0 1 17.5 20z"
GLOBE = lingkaran(12, 12, 9)


def gir(x, y, luar, dalam, gigi=8):
    t = []
    for i in range(gigi):
        a = i * 360 / gigi
        t += [kutub(x, y, dalam, a - 15), kutub(x, y, luar, a - 9), kutub(x, y, luar, a + 9), kutub(x, y, dalam, a + 15)]
    return poli(t, True)


def jari(x, y, dalam, luar, banyak, mulai=0):
    return "".join(poli([kutub(x, y, dalam, mulai + i * 360 / banyak), kutub(x, y, luar, mulai + i * 360 / banyak)]) for i in range(banyak))


def salju():
    d = ""
    for i in range(6):
        a = 30 + i * 60
        p = kutub(12, 12, 6, a)
        d += poli([(12, 12), kutub(12, 12, 9.5, a)]) + poli([kutub(*p, 3, a - 50), p, kutub(*p, 3, a + 50)])
    return d


def spiral():
    return poli([kutub(12.5, 12.5, 0.8 + 8.2 * i / 60, i * 15) for i in range(61)])


def radiasi():
    d = ""
    for a in (-90, 30, 150):
        (x1, y1), (x2, y2) = kutub(12, 12, 3.6, a - 30), kutub(12, 12, 9.5, a - 30)
        (x3, y3), (x4, y4) = kutub(12, 12, 9.5, a + 30), kutub(12, 12, 3.6, a + 30)
        d += f"M{n(x1)} {n(y1)}L{n(x2)} {n(y2)}A9.5 9.5 0 0 1 {n(x3)} {n(y3)}L{n(x4)} {n(y4)}A3.6 3.6 0 0 0 {n(x1)} {n(y1)}z"
    return d


def kipas():
    luar = [kutub(12, 18, 11.5, a) for a in range(-165, -14, 5)]
    rusuk = "".join(poli([(12, 18), kutub(12, 18, 11.5, a)]) for a in (-128, -90, -52))
    return poli([(12, 18)] + luar, True), rusuk


def dna():
    kiri = lambda y: 12 - 5.5 * cos((y - 2.5) / 19 * 2 * pi * 0.75)
    a = poli([(kiri(2.5 + i * 0.95), 2.5 + i * 0.95) for i in range(21)])
    b = poli([(24 - kiri(2.5 + i * 0.95), 2.5 + i * 0.95) for i in range(21)])
    anak = "".join(poli([(kiri(y), y), (24 - kiri(y), y)]) for y in (4, 6.6, 12, 14.7, 17.4))
    return anak, a + b


ORBIT = "".join(f'<ellipse cx="12" cy="12" rx="10.5" ry="4.4" transform="rotate({s} 12 12)"/>' for s in (45, 135))
DNA_ANAK, DNA_TALI = dna()
KIPAS, RUSUK = kipas()

# ---------- mapel ----------
MAPEL = {
    "matematika": B("M13 13h8v8h-8zM3 3h8v8H3z") + G("M4 7h6M7 4v6M14 7h6M5 15l4 4M5 19l4-4M14 17h6") + T((17, 14.2), (17, 19.8), r=1.1),
    "matematika-tingkat-lanjut": B(kurva(lambda x: 11.5 - 6 * sin(2 * pi * (x - 4.5) / 16), 4.5, 12.5), "z") + G(SUMBU, kurva(lambda x: 11.5 - 6 * sin(2 * pi * (x - 4.5) / 16), 4.5, 20.5)),
    "fisika": W(lingkaran(12, 12, 2.4)) + ORBIT,
    "kimia": B("M6.3 15h11.4l2.2 4a1.4 1.4 0 0 1-1.25 2H5.35a1.4 1.4 0 0 1-1.25-2z") + G(LABU, "M6.3 15h11.4") + T((10.5, 18), r=1),
    "biologi": W(DAUN) + G("M3 21.5C6 16.5 9.5 12.8 15 9.5"),
    "ipa": W("M9.5 3.5l4-1.3 3 8.8-4 1.3z") + G("M4 21h16M7 17.5h7M15.6 8.3A6.5 6.5 0 0 1 16 21"),
    "ekonomi": B("M3.5 17h3v4h-3zM8.5 14.5h3V21h-3zM13.5 12h3v9h-3zM18.5 9.5h3V21h-3z") + G("M3 21h18.5M3.5 11.5L9 7.5l3 1.5 6.5-5.5M14.5 3.2h4.3v4.3"),
    "bahasa-indonesia": B("M12 6.5C10 4.7 6.8 4 2.5 4v14.5c4.3 0 7.5.7 9.5 2.5z") + G(BUKU, "M12 6.5V21M15.2 9.2c1-.4 2-.6 3-.7M15.2 13.2c1-.4 2-.6 3-.7"),
    "bahasa-inggris": W(BALON) + G("M8.8 14L12 6.8l3.2 7.2M9.9 11.6h4.2"),
    "bahasa-inggris-tingkat-lanjut": W("M4.5 3h9A2.5 2.5 0 0 1 16 5.5v4a2.5 2.5 0 0 1-2.5 2.5H9l-4 3.5V12h-.5A2.5 2.5 0 0 1 2 9.5v-4A2.5 2.5 0 0 1 4.5 3z")
    + G("M19 8.5h.5A2.5 2.5 0 0 1 22 11v4a2.5 2.5 0 0 1-2.5 2.5H19V21l-4-3.5h-3.5a2.5 2.5 0 0 1-2-1M5.8 7.5h6.4"),
    "ips": B("M9 3.5l6 2.5v14.5L9 18z") + G("M3 6l6-2.5L15 6l6-2.5V18l-6 2.5L9 18l-6 2.5zM9 3.5V18M15 6v14.5"),
    "pendidikan-pancasila": W(PERISAI) + f'<path class="t" d="{bintang(12, 11.6, 4.4, 1.9)}"/>',
    "agama-islam": W("M5 21v-6.5C5 11 8.5 9.5 12 6c3.5 3.5 7 5 7 8.5V21z") + G("M2.5 21h19M12 6V5M9.5 21v-3a2.5 2.5 0 0 1 5 0v3M13 1.6a1.5 1.5 0 1 0 0 2.4"),
    "agama-kristen": W("M9.5 2.5h5V8H20v5h-5.5v8.5h-5V13H4V8h5.5z"),
    "agama-katolik": W("M5 21v-8l7-5 7 5v8z") + G("M2.5 21h19M12 8V1.5M9.8 3.7h4.4M10 21v-3.5a2 2 0 0 1 4 0V21"),
    "agama-hindu": W("M2.5 21v-3H4v-4h1.5v-4H7V6l3-3.5V21z", "M21.5 21v-3H20v-4h-1.5v-4H17V6l-3-3.5V21z"),
    "agama-buddha": B(lingkaran(12, 12, 9)) + G(lingkaran(12, 12, 9), jari(12, 12, 2.5, 9, 8)) + T((12, 12), r=2.2),
    "agama-khonghucu": W("M12 4a6 6 0 0 0-6 6c0 4-1 6-2.5 7.5h17C19 16 18 14 18 10a6 6 0 0 0-6-6z") + G("M12 4V2M10 20.5a2 2 0 0 0 4 0"),
    "kepercayaan-terhadap-tuhan-yme": W("M6 16a6 6 0 0 1 12 0z") + G("M2 16h20M5 20h14M12 3v3.5M4 8l2 2M20 8l-2 2"),
    "bahasa-indonesia-tingkat-lanjut": B("M4 3h12v18H4z") + G("M17 11v10H4V3h8M7.5 8H11M7.5 12.5h2M7.5 17H13", "M20 3.5l1.5 1.5-7.5 7.5-2.5 1 1-2.5z"),
    "bahasa-jepang": W(BALON) + G("M8 7h8c-.3 1.8-1.3 3-3 3.8M12 9c0 2.5-.8 4.3-2.8 5.5"),
    "bahasa-korea": W(BALON) + G("M7 7.3h4.5c0 3-1.5 5.2-4.3 6.5M15 6.3v8.4M15 10.3h2.3"),
    "bahasa-mandarin": W(BALON) + G("M8 8h8v4H8zM12 5.8v9"),
    "geografi": W("M12 17c-4-4.5-6-7.3-6-9.7a6 6 0 0 1 12 0c0 2.4-2 5.2-6 9.7z") + G("M7.5 15.5C4.8 16 3 17 3 18.2 3 20.2 7 21.5 12 21.5s9-1.3 9-3.3c0-1.2-1.8-2.2-4.5-2.7") + T((12, 7.5), r=1.8),
    "sejarah": B("M8 6.5h8L12 12zM7 21l5-5 5 5z") + G("M5 2.5h14M5 21.5h14M7 2.5V6c0 3 5 4 5 6s-5 3-5 6v3.5M17 2.5V6c0 3-5 4-5 6s5 3 5 6v3.5"),
    "sosiologi": W(lingkaran(9, 7.5, 3.5)) + G("M2.5 20.5a6.5 6.5 0 0 1 13 0M16 4.3a3.5 3.5 0 0 1 0 6.5M18 14.5a6.5 6.5 0 0 1 3.5 6"),
    "antropologi": B("M5.2 11.5h13.6c.3 1 .3 2.5-.3 4h-13c-.6-1.5-.6-3-.3-4z") + G("M8 2.5h8M9 2.5v4C6.5 8 5 10.5 5 13.5c0 3.5 2 6 4 8h6c2-2 4-4.5 4-8 0-3-1.5-5.5-4-7v-4M5.3 11.5h13.4M5.6 15.5h12.8"),
    "ipas": W(lingkaran(10.5, 10.5, 7.5)) + G("M16 16l5.5 5.5M7.5 14C8 9.5 10 7.5 14 7c.2 4-1.8 6.3-5.5 6"),
    "informatika": W("M4.5 4h15v11.5h-15z") + G("M2 19.5h20M10 7.5l-2.3 2.3L10 12M14 7.5l2.3 2.3L14 12"),
    "koding-dan-kecerdasan-artifisial": W("M6.5 7h11A2.5 2.5 0 0 1 20 9.5v8a2.5 2.5 0 0 1-2.5 2.5h-11A2.5 2.5 0 0 1 4 17.5v-8A2.5 2.5 0 0 1 6.5 7z") + G("M12 7V3.5M9.5 16.3h5M1.7 12v3M22.3 12v3") + T((9, 12.2), (15, 12.2), r=1.5) + T((12, 2.8), r=1.3),
    "pjok": W(GLOBE) + G("M12 3v18M3 12h18M5.6 5.6c4 3.6 4 9.2 0 12.8M18.4 5.6c-4 3.6-4 9.2 0 12.8"),
    "prakarya-budi-daya": W("M5 14h14l-1.5 7.5h-11z") + G("M12 14V6.5M12 9.5C12 6 9.8 4 5.5 4c0 3.7 2.2 5.5 6.5 5.5zM12 7.5c0-3 2-5 6.5-5 0 3.3-2.2 5-6.5 5z"),
    "prakarya-kerajinan": W(lingkaran(6, 18, 3), lingkaran(18, 18, 3)) + G("M7.7 15.5L17 2.5M16.3 15.5L7 2.5"),
    "prakarya-pengolahan": W("M4 10.5h16V17a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4z") + G("M1.5 12.5H4M20 12.5h2.5M8.5 7c-1.2-1.5 1.2-2.5 0-4.5M12 7c-1.2-1.5 1.2-2.5 0-4.5M15.5 7c-1.2-1.5 1.2-2.5 0-4.5"),
    "prakarya-rekayasa": W("M14.5 6.5a5 5 0 0 1 6.3-3.3L17.5 6.5l.5 2 2 .5 3-3.3a5 5 0 0 1-6.5 6L7.5 20.5a2.5 2.5 0 0 1-4-3.5l9-9a5 5 0 0 1 2-1.5z") + T((5.8, 18.3), r=1),
    "seni-musik": W(lingkaran(6.5, 18, 3), lingkaran(17.5, 16, 3)) + G("M9.5 18V6l11-2.5V16M9.5 10l11-2.5"),
    "seni-rupa": W("M12 3a9 9 0 1 0 0 18c1.5 0 2.2-1 2-2.2-.3-1.8.7-2.8 2.5-2.8H18a3 3 0 0 0 3-3c0-5.5-4-10-9-10z") + T((7.5, 12), (9.5, 7.8), (14.3, 7.3), (17.5, 10.8), r=1.3),
    "seni-tari": W(KIPAS) + G(RUSUK),
    "seni-teater": W("M4 4c5 1.8 11 1.8 16 0v8c0 5-3.5 8-8 9.5C7.5 20 4 17 4 12z") + G("M7.5 10.5c.8-1 2-1 2.8 0M13.7 10.5c.8-1 2-1 2.8 0M8.5 14.5c2 2.3 5 2.3 7 0"),
    "utbk": W(lingkaran(12, 13.5, 8)) + G("M9.5 2.5h5M12 2.5v3M12 13.5l3-3M18.2 6.2l1.4 1.4"),
    "olimpiade": W("M7 3h10v6a5 5 0 0 1-10 0z") + G("M7 5H3.5v1.5A3.5 3.5 0 0 0 7 10M17 5h3.5v1.5A3.5 3.5 0 0 1 17 10M12 14v4M8 21h8"),
    "umum": W("M4.5 5A2.5 2.5 0 0 1 7 2.5h12.5v15H7A2.5 2.5 0 0 0 4.5 20z") + G("M4.5 20A1.5 1.5 0 0 0 6 21.5h13.5v-4M8.5 7h7"),
}

# ---------- topik bab ----------
TOPIK = {
    # matematika
    "garis-bilangan": W(lingkaran(16, 12, 3)) + G("M2 12h11M19 12h3M4.5 9v6M9 9v6M4 4h4M15 4h4M17 2v4"),
    "pecahan": B("M12 12V3a9 9 0 0 1 9 9z") + G(GLOBE, "M12 3v18M3 12h18"),
    "rasio": W("M3 5h7v5H3z", "M3 14h7v5H3z") + G("M14 5h7v14h-7zM14 9.7h7M14 14.3h7"),
    "aljabar": B(lingkaran(9, 14, 7)) + G("M4.5 9.5l9 10M13.5 9.5l-9 10M16.5 5.2a2 2 0 1 1 3.5 1.3L16.5 10.5h4"),
    "kesebangunan": W("M2.5 20l5-8 5 8z") + G("M10 9.5L14.5 3l7.5 17h-6"),
    "diagram-batang": W("M9.5 5h5v16h-5z") + G("M3 12h6.5v9H3zM14.5 9H21v12h-6.5z"),
    "eksponen": B("M4 19C13 18 18 13 19 3v17H4z") + G(SUMBU, "M5 18C13 17.5 18 13 19 3.5"),
    "segitiga-siku": W("M4 3.5V20h16.5z") + G("M4 15.5h4.5V20"),
    "sudut": W("M3 20L20.5 5V20z") + G("M9.5 20c0-2-.6-3.7-1.7-5"),
    "timbangan": W("M2.5 13L6 6l3.5 7a3.5 3.5 0 0 1-7 0z", "M14.5 13L18 6l3.5 7a3.5 3.5 0 0 1-7 0z") + G("M12 3v18M7.5 21h9M6 6l6-1 6 1"),
    "pemetaan": B("M2.5 12a3.5 9 0 1 0 7 0 3.5 9 0 1 0-7 0z") + G("M2.5 12a3.5 9 0 1 0 7 0 3.5 9 0 1 0-7 0zM14.5 12a3.5 9 0 1 0 7 0 3.5 9 0 1 0-7 0zM6 8l11.5 7M6 15.5l11.5-7") + T((6, 8), (6, 15.5), (18, 8.5), (18, 15)),
    "garis-lurus": B("M4 20V16L18 6v14z") + G(SUMBU, "M4 16.5L20 5"),
    "garis-potong": B(lingkaran(12.2, 11.5, 4)) + G(SUMBU, "M5.5 17L19 6M5.5 6L19 17") + T((12.2, 11.5), r=1.7),
    "daerah": W("M4 20V8l7 2.5L15.5 20z") + G(SUMBU, "M4 8l15 5.5M8.5 5l8.5 15"),
    "kubus": B("M12 2.5l8.5 4.8L12 12 3.5 7.3z") + G("M12 2.5l8.5 4.8v9.4L12 21.5l-8.5-4.8V7.3zM12 12v9.5M12 12l8.5-4.7M12 12L3.5 7.3"),
    "cermin": W("M9 6v12H2.5z") + G("M15 6v12h6.5zM12 3v2.5M12 9v2.5M12 15v2.5M12 20.5v1"),
    "dadu": W("M6 3h12a3 3 0 0 1 3 3v12a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3V6a3 3 0 0 1 3-3z") + T((8, 8), (16, 8), (12, 12), (8, 16), (16, 16), r=1.4),
    "tangga": W("M3 21v-4.5h4.5V12H12V7.5h4.5V3H21v18z"),
    "parabola": B("M6 4c2 17 10 17 12 0z") + G(SUMBU, "M6.5 4c2 16 9 16 11 0"),
    "sebaran": B("M4 20L20 5v7L10 20z") + G(SUMBU, "M6 17L19 5") + T((8, 11), (11, 15.5), (13, 8), (17, 11.5), r=1.3),
    "jari-jari": W(GLOBE) + G("M12 12l6.4-6.4") + T((12, 12), r=1.6),
    "koin": W(lingkaran(9, 9, 6.5)) + G("M9 6v6M18 10.5a6 6 0 1 1-7.5 8.2"),
    "percabangan": W(lingkaran(5, 12, 2.5)) + G("M7.5 11L16 6M7.5 13L16 18", lingkaran(18.3, 5, 2.5), lingkaran(18.3, 19, 2.5), "M7.5 12H16") + T((18.3, 12), r=1.6),
    "matriks": B("M7 5h4v14H7z") + G("M7 3H3.5v18H7M17 3h3.5v18H17") + T((9, 7.5), (15, 7.5), (9, 12), (15, 12), (9, 16.5), (15, 16.5), r=1.4),
    "vektor": B("M4 20L10 7l10-3z") + G("M4 20L10 7M4 20L20 4M14 4h6v6M7.2 8.5L10 7l1 3"),
    "limit": B("M4 8h16v3C12 11.5 7 14 5 20H4z") + G(SUMBU, "M5.5 18C7 12 11 9.5 20 9.2M5 6h2.5M11 6h2.5M17 6h2.5"),
    # fisika
    "spidometer": W("M3.5 18.5a9.5 9.5 0 1 1 17 0z") + G("M12 14.5L16 9M6 13h.5M12 7.5V8M17.5 13h.5"),
    "dorong": W("M10 8h11v11H10z") + G("M2 13.5h5.5M5 10.5l3 3-3 3M2 21.5h20"),
    "lintasan": W(lingkaran(19, 14.5, 2.5)) + G("M3 20C5 5 14 1 18 10M2 21.5h20") + T((3, 20), r=0.8),
    "tumbukan": W(lingkaran(6, 14, 4), lingkaran(18, 14, 4)) + G("M12 3v3M8 4l1.5 2.5M16 4l-1.5 2.5M3 21h18"),
    "putaran": W(lingkaran(12, 12, 3.5)) + G("M20.5 12A8.5 8.5 0 1 1 17.5 5.5M18 2v4h-4"),
    "tetes": W(TETES) + G("M9 15a3 3 0 0 0 3 3"),
    "tekanan": W("M5 9h14v12H5z") + G("M12 1.5V9M9 6l3 3 3-3M8 13h8M8 17h8"),
    "gelombang": B("M2 12c1.7-9 5-9 6.7 0z", "M15.3 12c1.7-9 5-9 6.7 0z") + G(kurva(lambda x: 12 - 6.5 * sin((x - 2) / 20 * 3 * pi), 2, 22, 36)),
    "lensa": W("M12 2.5c4 5.5 4 13.5 0 19-4-5.5-4-13.5 0-19z") + G("M2 7h8M14 7l8 8M2 17h8M14 17l8-8"),
    "termometer": B(lingkaran(10, 17, 3)) + G("M13.5 13.5V5a3.5 3.5 0 0 0-7 0v8.5a5 5 0 1 0 7 0zM10 8v8M17.5 5H21M17.5 9H20M17.5 13H21"),
    "api": W("M12 2.5c1 4 6.5 6.5 6.5 12a6.5 6.5 0 0 1-13 0c0-2.5 1.2-4.5 2.7-6 .3 2 1 3 2.3 3.5C10 8.5 10.5 5 12 2.5z") + G("M12 21a3 3 0 0 0 1.5-5.5"),
    "petir": W("M13 2L4.5 13.5H11L10 22l9.5-12.5H13z"),
    "baterai": B("M4 9h7v6H4z") + G("M3 7h15a1.5 1.5 0 0 1 1.5 1.5v7A1.5 1.5 0 0 1 18 17H3a1.5 1.5 0 0 1-1.5-1.5v-7A1.5 1.5 0 0 1 3 7zM22.5 10.5v3M5 12h3.5M12.5 12H16M14.2 10.3v3.4"),
    "lampu": W("M12 2.5a6.5 6.5 0 0 0-3.8 11.8c.8.6 1.3 1.5 1.3 2.5v.7h5v-.7c0-1 .5-1.9 1.3-2.5A6.5 6.5 0 0 0 12 2.5z") + G("M10 21.5h4M12 17v-5"),
    "arus-bolak": W(GLOBE) + G(kurva(lambda x: 12 - 3.2 * sin((x - 6.5) / 11 * 2 * pi), 6.5, 17.5)),
    "magnet": B("M4 3h5v5H4zM15 3h5v5h-5z") + G("M4 3h5v9a3 3 0 0 0 6 0V3h5v9a8 8 0 0 1-16 0zM4 8h5M15 8h5"),
    "antena": W(lingkaran(12, 8, 2.2)) + G("M12 10.5V21M8.5 21L12 12l3.5 9M7 12.5a6.5 6.5 0 0 1 0-9M17 3.5a6.5 6.5 0 0 1 0 9M4 15a10 10 0 0 1 0-14M20 1a10 10 0 0 1 0 14"),
    "chip": W("M9 9h6v6H9z") + G("M5 5h14v14H5zM9 2v3M15 2v3M9 19v3M15 19v3M2 9h3M2 15h3M19 9h3M19 15h3"),
    "jam": W(GLOBE) + G("M12 6.5V12l4 2.5"),
    "foton": W(bintang(17, 7, 5, 2.6, 8)) + G("M2.5 21.5c1.5-3 3-.5 4.3-2.2s-.6-3.4 1.2-4.6 3 1 4.3-.6-.1-2.5 1-3.6"),
    "radiasi": W(radiasi()) + T((12, 12), r=1.6),
    "penggaris": W("M2.5 16L16 2.5 21.5 8 8 21.5z") + G("M6 12.5l2 2M9 9.5l3 3M12 6.5l2 2"),
    # ipa dan biologi
    "gelas": B("M6 11h12v7.5a2.5 2.5 0 0 1-2.5 2.5h-7A2.5 2.5 0 0 1 6 18.5z") + G(GELAS, "M6 11h12"),
    "jejak": W("M12 11.5c-3 0-5.5 3-5.5 5.7 0 2 1.3 3.3 3 3.3 1 0 1.7-.5 2.5-.5s1.5.5 2.5.5c1.7 0 3-1.3 3-3.3 0-2.7-2.5-5.7-5.5-5.7z") + T((4.6, 11.5), (9, 6), (15, 6), (19.4, 11.5), r=2),
    "pohon": W("M12 2.5l5 6.5h-2.5l4.5 7.5H5L9.5 9H7z") + G("M12 16.5v5M8 21.5h8"),
    "tunas": W("M12 13c0-4.5-3-7-8.5-7 0 5 3 7.5 8.5 7z", "M12 10.5c0-4.5 3-7 8.5-7 0 5-3 7.5-8.5 7z") + G("M12 10.5V21M6 21h12"),
    "planet": W(lingkaran(12, 12, 5.5)) + G("M7 13.8c-3.3 2.4-5 4.3-4.4 5.1 1 1.3 6.2-1.5 11.6-5.8S22.6 5.6 21.6 4.3c-.6-.8-2.7-.1-5.6 1.5"),
    "jantung": W("M12 20.5S3 15 3 8.8A4.8 4.8 0 0 1 12 6.5a4.8 4.8 0 0 1 9 2.3C21 15 12 20.5 12 20.5z") + G("M3.5 12H8l1.5-3 3 6 1.5-3h6.5"),
    "paru": W("M9.5 9C6 9 3 14 3 18c0 2 1 3 2.5 3 2.5 0 4-1.5 4-4z", "M14.5 9C18 9 21 14 21 18c0 2-1 3-2.5 3-2.5 0-4-1.5-4-4z") + G("M12 2.5V9M12 9l-2.5 3M12 9l2.5 3"),
    "gir": W(gir(12, 12, 10, 7.3)) + G(lingkaran(12, 12, 3)),
    "corong": W("M3 4h18l-7 8.5v5L10 20v-7.5z") + T((12, 22), r=0.9),
    "otak": W("M12 5a3 3 0 0 0-5.5-1.5A3.2 3.2 0 0 0 4 8.5a3.7 3.7 0 0 0 0 6 3.5 3.5 0 0 0 3.5 5A3 3 0 0 0 12 19z") + G("M12 5a3 3 0 0 1 5.5-1.5A3.2 3.2 0 0 1 20 8.5a3.7 3.7 0 0 1 0 6 3.5 3.5 0 0 1-3.5 5A3 3 0 0 1 12 19zM16 9.5h-1.5M17 14h-2M8 9.5h1M7 14h2"),
    "pil": W("M5.2 12.3l7.1-7.1a4.6 4.6 0 0 1 6.5 6.5l-7.1 7.1a4.6 4.6 0 0 1-6.5-6.5z") + G("M8.8 8.8l6.4 6.4"),
    "gender": W(lingkaran(9, 10, 5)) + G("M9 15v6.5M6.5 19h5M12.6 6.4L20 3M15.5 2.5h5V7.5"),
    "dna": B("M7 3h10l-3 5h-4zM7 12h10v5H7z") + G(DNA_ANAK, DNA_TALI),
    "globe": W(GLOBE) + G("M3 12h18M12 3c-5 5-5 13 0 18M12 3c5 5 5 13 0 18"),
    "awan-matahari": B(AWAN) + G(AWAN, "M9.5 6.2A4 4 0 0 1 17 8M13 1v1.5M18.7 3.3l-1 1M21 9h-1.5"),
    "virus": W(lingkaran(12, 12, 5.5)) + G(jari(12, 12, 5.5, 9, 8)) + T(*[kutub(12, 12, 10, i * 45) for i in range(8)], r=1.1) + T((10.5, 11), (13.8, 13), r=1),
    "turbin": B(lingkaran(12, 9, 4)) + G("M12 11v10.5M9 21.5h6M12 9V2M12 9l6 3.5M12 9l-6 3.5") + T((12, 9), r=1.8),
    "sel": B(lingkaran(10.5, 11, 3.5)) + G("M12 3c5 0 9 3 9 8.5S17.5 21 12.5 21 3 17.5 3 12.5 7 3 12 3z", lingkaran(10.5, 11, 3.5)) + T((16.5, 9), (15.5, 16.2), (8, 17), r=1.1),
    "membran": W("M2.5 9.5h19v5h-19z") + G("M8 2v20M5 19l3 3 3-3M16 22V2M13 5l3-3 3 3"),
    "perisai": W(PERISAI) + G("M12 8v7M8.5 11.5h7"),
    "tulang": W("M7.2 13.8l6.6-6.6a2.7 2.7 0 1 1 4.5-2.5 2.7 2.7 0 1 1-1.5 5l-6.6 6.6a2.7 2.7 0 1 1-4.5 2.5 2.7 2.7 0 1 1 1.5-5z"),
    "enzim": W("M11 12l6.5-5.5A8.5 8.5 0 1 0 17.5 17.5z") + G("M22 8.5v7L17.5 12z") + T((9.5, 7.3), r=1.1),
    "toples": B("M5.5 12h13v7a2 2 0 0 1-2 2h-9a2 2 0 0 1-2-2z") + G("M7 3h10v3H7zM7 6C6 7 5.5 8 5.5 9.5V19a2 2 0 0 0 2 2h9a2 2 0 0 0 2-2V9.5C18.5 8 18 7 17 6M5.5 12h13") + T((10, 15), (14, 16.5), (11.5, 18.5), r=0.9),
    "belah": W("M12 7.5A5.5 5.5 0 1 0 12 16.5 5.5 5.5 0 1 0 12 7.5z") + T((7, 12), (17, 12), r=1.7),
    "fosil": B(lingkaran(12.5, 12.5, 8.5)) + G(spiral()),
    "surya": W(lingkaran(17, 7, 3)) + G("M17 1.5V2M22.5 7H22M21 3l-.4.4M21 11l-.4-.4M13 3l.4.4", "M13.5 11.5C6 10.5 3 14 3 21.5c7.5 0 11-3 10.5-10zM3 21.5l6-6"),
    # kimia
    "tabel-periodik": W("M2.5 9h5v5h-5z", "M16.5 4h5v5h-5z") + G("M2.5 4h5v15h-5zM7.5 14h9M7.5 9h14v10h-14zM12 9v10M16.5 4v15M16.5 14h5M2.5 14h5"),
    "atom": W(lingkaran(12, 12, 2.6)) + G(GLOBE) + T((12, 3), (4.2, 16.5), (19.8, 16.5), r=1.9),
    "molekul": W(lingkaran(12, 8, 4)) + G("M9 11l-2.5 3.5M15 11l2.5 3.5", lingkaran(5.2, 17, 3), lingkaran(18.8, 17, 3)),
    "benzena": W(segi(12, 12, 9.5, 6)) + G(lingkaran(12, 12, 4)),
    "tabung": B("M8 12h8v5.5a4 4 0 0 1-8 0z") + G("M6.5 2.5h11M8 2.5v15a4 4 0 0 0 8 0v-15M8 12h8") + T((11, 15.5), (13.2, 18), r=0.9),
    "pipet": W("M14 10l4.5-4.5a2.5 2.5 0 0 0-3.5-3.5L10.5 6.5z") + G("M8.5 5l8 8M12.3 8.3L4.5 16v3.5H8l7.8-7.8") + T((3.5, 22), r=0.9),
    "salju": B(lingkaran(12, 12, 5.5)) + G(salju()),
    "koloid": B("M6 9h12v9.5a2.5 2.5 0 0 1-2.5 2.5h-7A2.5 2.5 0 0 1 6 18.5z") + G(GELAS) + T((9.5, 11.5), (14, 10.8), (11.8, 14.5), (15.2, 15.5), (9.3, 17.8), (13.3, 18.2), r=1),
    "rantai": W("M10 7H7a5 5 0 0 0 0 10h3a5 5 0 0 0 5-5z") + G("M14 17h3a5 5 0 0 0 0-10h-3a5 5 0 0 0-5 5"),
    # ekonomi
    "keranjang": W("M6 7h15.5l-2 8.5H8z") + G("M2 3.5h3L8 15.5") + T((9.5, 19.8), (17.5, 19.8), r=1.6),
    "koper": W("M4 7.5h16A1.5 1.5 0 0 1 21.5 9v10a1.5 1.5 0 0 1-1.5 1.5H4A1.5 1.5 0 0 1 2.5 19V9A1.5 1.5 0 0 1 4 7.5z") + G("M8.5 7.5V5A1.5 1.5 0 0 1 10 3.5h4A1.5 1.5 0 0 1 15.5 5v2.5M2.5 13h19M12 12v2.5"),
    "bank": W("M12 2.5L21.5 8h-19z") + G("M5 11v6.5M10 11v6.5M14 11v6.5M19 11v6.5M2.5 21h19"),
    "struk": W("M5 2.5h14v19l-2.3-1.8-2.4 1.8L12 19.7l-2.3 1.8-2.4-1.8L5 21.5z") + G("M8.5 15l7-7") + T((9.2, 8.5), (14.8, 14.5), r=1.3),
    "gedung": W("M4 21V4h10v17z") + G("M14 9h6v12M2 21h20M7.5 8h3M7.5 12h3M7.5 16h3M17 13v0M17 17v0"),
    "kalkulator": B("M7.5 5.5h9v4h-9z") + G("M6 2.5h12A1.5 1.5 0 0 1 19.5 4v16a1.5 1.5 0 0 1-1.5 1.5H6A1.5 1.5 0 0 1 4.5 20V4A1.5 1.5 0 0 1 6 2.5zM8 6h8v3.5H8z") + T((8.5, 13.5), (12, 13.5), (15.5, 13.5), (8.5, 17.5), (12, 17.5), (15.5, 17.5), r=1.1),
    # bahasa
    "kaca-pembesar": W(lingkaran(10.5, 10.5, 7)) + G("M15.7 15.7l5.8 5.8M7.5 9h6M7.5 12.5h4"),
    "kamus": W("M3 4h18v16H3z") + G("M5.8 16l3-8 3 8M6.8 13.5h4", lingkaran(16, 13.8, 2.3), "M18.3 11.5V16"),
    "daftar": W("M3 4h5v4H3z") + G("M11 6h10M7 12h14M7 17h14M3.5 12v0M3.5 17v0"),
    "koran": B("M6 8h6v5H6z") + G("M3 4h14v15a2 2 0 0 0 2 2H5a2 2 0 0 1-2-2zM17 9h4v10a2 2 0 0 1-4 0M6 8h6v5H6zM14 8v0M6 17h8"),
    "cerita": B("M12 6.5C10 4.7 6.8 4 2.5 4v14.5c4.3 0 7.5.7 9.5 2.5z") + G(BUKU, "M12 6.5V21") + f'<path class="t" d="{bintang(17, 10.5, 3.2, 1.4)}"/>',
    "pena": W("M20.5 3C12 3 6 8 6 17.5 14.5 17 20 12.5 20.5 3z") + G("M3.5 21L13 10.5M10.5 13.5h5"),
    "gambar": W("M3 18l5.5-6 4 4 3-2.5L21 18v2H3z") + G("M3 4h18v16H3z") + T((16, 8.8), r=1.8),
    "kalender": W("M3 5h18v5H3z") + G("M3 5h18v15.5H3zM8 2.5V6M16 2.5V6") + T((8, 14), (12, 14), (16, 14), (8, 17.5), (12, 17.5), r=1.1),
    "langkah": W("M5 3h14v18H5z") + G("M8 8l1.2 1.2L11.5 7M14 8h2M8 14l1.2 1.2 2.3-2.2M14 14h2"),
    "megafon": W("M3 9.5v5h3.5L17 19.5v-15L6.5 9.5z") + G("M7 14.5l1.5 6h3l-1.3-5M20 9.5a4 4 0 0 1 0 5"),
    "lencana": W(gir(12, 12, 9.8, 8.6, 10)) + G("M8 12.2l2.8 2.8L16 9.5"),
    "surat": W("M2.5 5h19v14h-19z") + G("M3 6l9 7.5L21 6"),
    # kelompok ujian (kotak judul di beranda)
    "toga": W("M12 4L1.5 9 12 14l10.5-5z") + G("M6 11.3V16c0 1.7 2.7 3 6 3s6-1.3 6-3v-4.7M22.5 9v6"),
    "kompas": W(bintang(12, 12, 6.5, 2.2, 4)) + G(GLOBE),
    # umum
    "target": W(GLOBE) + G(lingkaran(12, 12, 5)) + T((12, 12), r=1.7),
    "papan-cek": W("M5 4.5h14v17H5z") + G("M9 2.5h6v4H9zM8.5 14l2.5 2.5L15.5 11"),
    "pensil": W("M4 20l1-5L16 4l4 4L9 19z") + G("M13.5 6.5l4 4"),
}

# Warna mapel: (tema terang, tema gelap, warna kedua di dalam ikon). Tema gelap None = dihitung.
KUNING, LANGIT, MERAH_MUDA = "#ffc93d", "#63d2ff", "#ff9ecb"
WARNA = {
    "Matematika": ("#2447f9", "#7f95ff", KUNING), "Matematika Tingkat Lanjut": ("#a16207", "#facc15", LANGIT), "Fisika": ("#7c3aed", "#b18cff", KUNING),
    "Kimia": ("#0e8f8a", "#3cc8c0", KUNING), "Biologi": ("#16a34a", "#4ade80", KUNING), "IPA": ("#e2620d", "#fb923c", LANGIT), "Ekonomi": ("#c2410c", "#fdba74", LANGIT),
    "Bahasa Indonesia": ("#be123c", "#fb7185", KUNING), "Bahasa Inggris": ("#0369a1", "#38bdf8", KUNING), "Bahasa Inggris Tingkat Lanjut": ("#a21caf", "#e879f9", KUNING),
    "Bahasa Indonesia Tingkat Lanjut": ("#9f1239", None, KUNING), "Bahasa Jepang": ("#db2777", None, KUNING), "Bahasa Korea": ("#4338ca", None, MERAH_MUDA), "Bahasa Mandarin": ("#dc2626", None, KUNING),
    "IPS": ("#0f766e", None, KUNING), "IPAS": ("#0d9488", None, KUNING), "Pendidikan Pancasila": ("#b91c1c", None, KUNING), "Geografi": ("#047857", None, KUNING),
    "Sejarah": ("#92400e", None, KUNING), "Sosiologi": ("#7e22ce", None, KUNING), "Antropologi": ("#9a3412", None, LANGIT),
    "Agama Islam": ("#15803d", None, KUNING), "Agama Kristen": ("#1d4ed8", None, KUNING), "Agama Katolik": ("#6d28d9", None, KUNING), "Agama Hindu": ("#c2410c", None, KUNING),
    "Agama Buddha": ("#b45309", None, KUNING), "Agama Khonghucu": ("#b91c1c", None, KUNING), "Kepercayaan terhadap Tuhan YME": ("#0e7490", None, KUNING),
    "Informatika": ("#0284c7", None, KUNING), "Koding dan Kecerdasan Artifisial": ("#4f46e5", None, LANGIT), "PJOK": ("#ea580c", None, KUNING),
    "Prakarya Budi Daya": ("#4d7c0f", None, KUNING), "Prakarya Kerajinan": ("#be185d", None, KUNING), "Prakarya Pengolahan": ("#c2410c", None, KUNING), "Prakarya Rekayasa": ("#475569", None, KUNING),
    "Seni Musik": ("#9333ea", None, KUNING), "Seni Rupa": ("#e11d48", None, KUNING), "Seni Tari": ("#c026d3", None, KUNING), "Seni Teater": ("#7c2d12", None, KUNING),
}
# Kelompok yang bukan kelas: pola namanya, ikon, dan warna. Kelas 7 sampai 12 tetap memakai angka.
GRUP = [
    ("^tka smp", "papan-cek", ("#0284c7", None, KUNING)), ("^tka sma pilihan", "kompas", ("#9333ea", None, KUNING)), ("^tka", "toga", ("#2447f9", "#7f95ff", KUNING)),
    ("^utbk", "utbk", ("#db2777", None, KUNING)), ("^olimpiade", "olimpiade", ("#b45309", None, LANGIT)), ("^psikotes", "otak", ("#4f46e5", None, KUNING)), ("^(?!kelas)", "umum", ("#0f766e", None, KUNING)),
]
# Warna kotak ikon bab, menurut topiknya, supaya satu halaman tidak sewarna semua.
WARNA_TOPIK = {
    "#dc2626": "api jantung tumbukan megafon sebaran kesebangunan kompas virus",
    "#ea580c": "termometer tangga tulang rasio enzim keranjang koran",
    "#b45309": "penggaris baterai jejak kubus koin koper fosil corong struk timbangan lencana",
    "#16a34a": "globe pohon tunas surya garis-lurus percabangan daftar kalkulator turbin parabola",
    "#0f766e": "chip tabung sel pemetaan perisai matriks lintasan gedung kalender koloid segitiga-siku",
    "#0284c7": "gelas tetes awan-matahari salju dadu membran paru lensa kaca-pembesar limit pecahan",
    "#2447f9": "papan-cek garis-bilangan atom gelombang spidometer garis-potong bank langkah jam toga",
    "#4f46e5": "planet magnet sudut foton daerah tabel-periodik surat putaran",
    "#7c3aed": "dorong petir aljabar otak antena benzena vektor cerita eksponen belah",
    "#c026d3": "pipet dna cermin arus-bolak molekul pena pil diagram-batang gambar",
    "#db2777": "toples tekanan gender jari-jari lampu radiasi rantai target kamus",
    "#475569": "gir pensil",
}
# kelas yang "mapel"-nya bukan nama mapel (aplikasi Kuis)
WARNA_AWALAN = {"Simulasi UTBK": ("#db2777", None, KUNING), "Simulasi Psikotes": ("#4f46e5", None, KUNING), "Kelas ": ("#b45309", None, LANGIT)}


def cerah(h):
    """Versi untuk latar gelap: warna yang sama, dibuat terang sampai terbaca."""
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
    hue, terang, jenuh = colorsys.rgb_to_hls(r, g, b)
    while True:
        warna = "#" + "".join(f"{round(x * 255):02x}" for x in colorsys.hls_to_rgb(hue, terang, min(jenuh, 0.9)))
        if kontras(warna, "#0e1430") >= 6.5:
            return warna
        terang += 0.02


def kontras(a, b):
    def luminans(h):
        v = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        v = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in v]
        return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]
    a, b = sorted((luminans(a), luminans(b)))
    return (b + 0.05) / (a + 0.05)


def tulis_css():
    baris = ["/* Dibuat scripts/buat_ikon.py di repo Nalarin Learn; jangan diubah langsung.",
             "   --c warna mapel, --t warna kotak ikon (sama di kedua tema), --i2 warna kedua di dalam ikon. */",
             ":root{--c:#2447f9;--t:#2447f9;--i2:" + KUNING + "}", ':root[data-theme="dark"]{--c:#8fa2ff}']
    pilih = [(f'[data-mapel="{m}"]', w) for m, w in WARNA.items()] + [(f'[data-mapel^="{m}"]', w) for m, w in WARNA_AWALAN.items()] + [(f'[data-grup="{i}"]', w) for _, i, w in GRUP]
    for p, (terang, _, kedua) in pilih:
        assert kontras(terang, "#ffffff") >= 3, p
        baris.append(f"{p}{{--c:{terang};--t:{terang};--i2:{kedua}}}")
    baris += [f':root[data-theme="dark"] {p}{{--c:{gelap or cerah(terang)}}}' for p, (terang, gelap, _) in pilih]
    topik = {i: w for w, nama in WARNA_TOPIK.items() for i in nama.split()}
    assert set(topik) == set(TOPIK), f"topik tanpa warna: {set(TOPIK) ^ set(topik)}"
    slug = {re.sub(r"[^a-z0-9]+", "-", m.lower()): w for m, w in WARNA.items()}
    lain = {**slug, **{i: w for _, i, w in GRUP if i in MAPEL}}
    for w, nama in WARNA_TOPIK.items():
        assert kontras(w, "#ffffff") >= 3, w
        baris.append(",".join(f'[data-topik="{i}"]' for i in nama.split()) + f"{{--t:{w};--i2:{LANGIT if w in ('#ea580c', '#b45309') else KUNING}}}")
    baris += [f'[data-topik="{i}"]{{--t:{w[0]};--i2:{w[2]}}}' for i, w in lain.items()]
    return "\n".join(baris) + "\n"


# Kata di judul bab (huruf kecil) dan ikonnya. Urutannya penting: yang pertama cocok dipakai.
ATURAN = [
    # soal campuran
    ("simulasi|try out|try-out", "target"), ("evaluasi akhir|sumatif|diagnostic|astsi", "papan-cek"),
    # bahasa
    ("strategi membaca|pemahaman bacaan|literasi", "kaca-pembesar"), ("kosakata", "kamus"), ("gagasan pokok", "daftar"),
    ("teks informasi|berita", "koran"), ("fiksi|narrative", "cerita"), ("puisi", "pena"), ("descriptive", "gambar"), ("recount", "kalender"),
    ("prosedur|procedure", "langkah"), ("exposition", "megafon"), ("discussion", "diskusi"), ("kredibilitas", "lencana"), ("sintesis informasi", "diagram-batang"), ("surat", "surat"),
    # ekonomi
    ("ilmu ekonomi|investasi|asas ekonomi", "koin"), ("permintaan", "keranjang"), ("pendapatan nasional", "naik"), ("ketenagakerjaan", "koper"), ("moneter", "bank"),
    ("fiskal", "struk"), ("badan usaha", "gedung"), ("ekonomi internasional", "globe"), ("akuntansi", "kalkulator"),
    # ipa, biologi
    ("metode ilmiah", "mikroskop"), ("zat dan perubahan", "gelas"), ("suhu|^kalor", "termometer"), ("keanekaragaman|klasifikasi", "jejak"), ("ekologi", "pohon"), ("tata surya", "planet"),
    ("peredaran darah|transpor", "jantung"), ("pernapasan", "paru"), ("pesawat sederhana", "gir"), ("tekanan", "tekanan"), ("pemisahan campuran", "corong"),
    ("tanah|tumbuh|kimia hijau", "tunas"), ("koordinasi", "otak"), ("aditif", "pil"), ("reproduksi", "gender"), ("biomolekul|genetik|pewarisan|modern", "dna"), ("isu-isu lingkungan|pengetahuan dan pemahaman umum", "globe"),
    ("virus", "virus"), ("terbarukan", "turbin"), ("iklim", "awan-matahari"), ("membran", "membran"), ("pertahanan tubuh", "perisai"), ("mobilitas|anatomi", "tulang"), ("enzim", "enzim"),
    ("respirasi|konvensional", "toples"), ("fotosintesis", "surya"), ("pembelahan", "belah"), ("evolusi", "fosil"), ("elektrokimia", "baterai"), ("menjelajah sel|bagian sel|bagian-bagian sel", "sel"),
    # kimia
    ("struktur atom", "atom"), ("periodik", "tabel-periodik"), ("ikatan kimia", "molekul"), ("titrasi", "pipet"), ("stoikiometri|hukum dasar kimia", "labu"), ("hidrokarbon|gugus fungsi", "benzena"),
    ("termokimia|termodinamika", "api"), ("kinetika", "stopwatch"), ("kesetimbangan kimia", "timbangan"), ("asam", "tabung"), ("hidrolisis", "gelas"), ("koligatif", "salju"), ("koloid", "koloid"), ("redoks", "petir"), ("polimer", "rantai"),
    # fisika
    ("gerak dan gaya|dinamika gerak|newton", "dorong"), ("kinematika", "spidometer"), ("pengukuran dan gerak|pengukuran dalam", "penggaris"), ("gerak parabola", "lintasan"), ("rotasi", "putaran"), ("momentum", "tumbukan"), ("fluida", "tetes"),
    ("elektromagnetik", "antena"), ("optik", "lensa"), ("gelombang", "gelombang"), ("listrik statis", "petir"), ("magnet, dan energi", "lampu"), ("arus searah", "baterai"), ("bolak-balik", "arus-bolak"), ("magnet", "magnet"),
    ("digital", "chip"), ("relativitas", "jam"), ("kuantum", "foton"), ("radioaktivitas", "radiasi"),
    # matematika
    ("rasional", "pecahan"), ("berpangkat|eksponen", "eksponen"), ("rasio|^perbandingan$", "rasio"), ("aljabar|polinomial", "aljabar"), ("kesebangunan", "kesebangunan"), ("data dan peluang|peluang", "dadu"), ("bivariat", "sebaran"),
    ("data|statistika", "diagram-batang"), ("pythagoras", "segitiga-siku"), ("trigonometri", "sudut"), ("sistem persamaan", "garis-potong"), ("garis lurus", "garis-lurus"), ("kuadrat|grafiknya", "parabola"), ("transformasi fungsi|limit", "limit"),
    ("transformasi|translasi", "cermin"), ("persamaan", "timbangan"), ("fungsi", "pemetaan"), ("bangun ruang|geometri dan pengukuran", "kubus"), ("baris", "tangga"), ("lingkaran", "jari-jari"), ("pencacahan", "percabangan"), ("matriks", "matriks"),
    ("program linear", "daerah"), ("vektor", "vektor"), ("bilangan", "garis-bilangan"), ("kuantitatif", "kalkulator"), ("penalaran matematika", "matematika"),
    # psikotes
    ("sinonim", "kamus"), ("antonim", "cermin"), ("analogi", "rantai"), ("pengelompokan", "daftar"), ("deret", "tangga"), ("aritmatika", "kalkulator"), ("logika penalaran", "timbangan"), ("analitik", "percabangan"), ("spasial", "kubus"),
    # lain-lain
    ("penalaran", "lampu"), ("norma", "pancasila"), ("geografi", "geografi"), ("sosiologi", "sosiologi"), ("semifinal|provinsi", "piala"), ("biologi", "daun"), ("fisika", "fisika"), ("latihan", "pensil"),
]
# ikon bab yang gambarnya sama dengan ikon mapel
SAMA = {"diskusi": "bahasa-inggris-tingkat-lanjut", "naik": "ekonomi", "mikroskop": "ipa", "labu": "kimia", "stopwatch": "utbk", "pancasila": "pendidikan-pancasila", "piala": "olimpiade", "daun": "biologi"}

JS = '''/* Dibuat scripts/buat_ikon.py di repo Nalarin Learn; jangan diubah langsung.
   Memilih ikon di ikon.svg dari nama mapel atau judul bab. Dipakai Learn (juga lewat Node) dan aplikasi Kuis. */
const Ikon = (() => {
  const MAPEL = %s;
  const ATURAN = %s.map(([kata, ikon]) => [new RegExp(kata), ikon]);
  const GRUP = %s.map(([pola, ikon]) => [new RegExp(pola, 'i'), ikon]);
  const slug = s => String(s || '').toLowerCase().replace(/[^a-z0-9]+/g, '-');
  const mapel = (m, kelas = '') => MAPEL.includes(slug(m)) ? slug(m) : /^UTBK/i.test(kelas) ? 'target' : /^Olimpiade/i.test(kelas) ? 'olimpiade' : /^Psikotes/i.test(kelas) ? 'otak' : 'umum';
  // judul yang tidak dikenal memakai ikon mapelnya
  const bab = (judul, m, kelas) => { const j = String(judul || '').toLowerCase(), a = ATURAN.find(([re]) => re.test(j)); return a ? a[1] : mapel(m, kelas); };
  // "TKA SMA Pilihan" → ikonnya; "Kelas 7" → '' (memakai angka)
  const grup = nama => { const a = GRUP.find(([re]) => re.test(nama)); return a ? a[1] : ''; };
  // kotak berwarna untuk ikon bab; warnanya dari [data-topik] di css/mapel.css
  const kotak = (nama, berkas, kelas) => `<span class="${kelas || 'bb'}" data-topik="${nama}">${svg(nama, berkas)}</span>`;
  const svg = (nama, berkas) => `<svg class="ik" viewBox="0 0 24 24" aria-hidden="true"><use href="${berkas}#${nama}"/></svg>`;
  return {mapel, bab, grup, svg, kotak, punya: m => MAPEL.includes(slug(m))};
})();
if(typeof module !== 'undefined') module.exports = Ikon;
'''


def main():
    gambar = {**MAPEL, **TOPIK}
    aturan = [(kata, SAMA.get(ikon, ikon)) for kata, ikon in ATURAN]
    for _, ikon in aturan:
        assert ikon in gambar, f"ikon {ikon} belum digambar"
    menganggur = set(TOPIK) - {i for _, i in aturan} - {i for _, i, _ in GRUP}
    if menganggur:
        print("digambar tetapi tidak dipakai:", ", ".join(sorted(menganggur)))

    isi = "\n".join(f'<symbol id="{nama}" viewBox="0 0 24 24">{g}</symbol>' for nama, g in gambar.items())
    # class diganti atribut style, karena <style> di berkas lain tidak selalu ikut lewat <use>
    isi = isi.replace('class="w"', 'style="fill:var(--i2,none)"').replace('class="b"', 'style="fill:var(--i2,none);stroke:none"').replace('class="t"', 'style="fill:currentColor;stroke:none"')
    svg = ('<svg xmlns="http://www.w3.org/2000/svg">\n<!-- Dibuat scripts/buat_ikon.py di repo Nalarin Learn; jangan diubah langsung. -->\n' + isi + "\n</svg>\n")
    mapel = [m for m in MAPEL if m not in ("utbk", "olimpiade", "umum")]
    js = JS % (json.dumps(mapel), json.dumps(aturan, ensure_ascii=False).replace("], [", "],\n    ["), json.dumps([[p, i] for p, i, _ in GRUP]))

    tujuan = [(AKAR / "assets", AKAR / "js"), (AKAR / "Kuis" / "Assets", AKAR / "Kuis" / "js")]
    css = tulis_css()
    hilang = {re.sub(r"[^a-z0-9]+", "-", m.lower()) for m in WARNA} ^ set(mapel)
    assert not hilang, f"mapel tanpa warna atau tanpa gambar: {hilang}"
    luar = AKAR.parent / "Kuis"
    if (luar / "daftar.json").exists():
        tujuan.append((luar / "Assets", luar / "js"))
    for aset, skrip in tujuan:
        (aset / "ikon.svg").write_text(svg, encoding="utf-8", newline="\n")
        (skrip / "ikon.js").write_text(js, encoding="utf-8", newline="\n")
        (skrip.parent / "css" / "mapel.css").write_text(css, encoding="utf-8", newline="\n")
    print(f"{len(gambar)} ikon, {len(svg.encode()) / 1024:.0f} KB, ditulis ke {len(tujuan)} tempat")

    # judul bab yang tidak cocok dengan aturan mana pun
    judul = {b["title"] for b in json.loads((AKAR / "katalog.json").read_text(encoding="utf-8"))["bab"]}
    for _, skrip in tujuan[1:]:
        for k in json.loads((skrip.parent / "daftar.json").read_text(encoding="utf-8"))["kuis"]:
            judul.add(re.sub(r"^\d+\s+", "", k["path"].split("/")[-2]))
    kosong = sorted(j for j in judul if not any(re.search(kata, j.lower()) for kata, _ in aturan))
    print(f"{len(judul) - len(kosong)} dari {len(judul)} judul bab punya ikon sendiri" + (". Belum: " + "; ".join(kosong) if kosong else ""))


if __name__ == "__main__":
    main()
