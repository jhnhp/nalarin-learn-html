---
judul: Persamaan Garis Singgung
soal: | 11, 12, 15, 16 | 10, 11, 12, 15
ringkas: Titik singgung, gradien, atau satu titik di luar. Ketiganya memakai satu syarat, yaitu jaraknya ke pusat sama dengan r.
pola: matematika
sampul: gambar/martil.webp
skrip: lingkaran
lama: garis-singgung-gradien-m, garis-singgung-luar-garis-kutub
---

## Teka-teki | Ke mana martilnya terbang?

![Atlet lontar martil memutar bola logam di ujung tali, di dalam lingkaran lempar berpagar jaring](gambar/martil.webp)

Atlet ini memutar martilnya makin cepat, lalu melepaskannya.

:::tebak martil
Dilihat dari atas, ke mana martil itu bergerak sesudah dilepas?
- Searah talinya, menjauhi atlet
- * Lurus, menyinggung lingkarannya
- Tetap melengkung seperti saat diputar
terbukti: Talinya tidak lagi membelokkannya.
meleset: Geraknya lurus dan menyinggung lingkaran, karena talinya tidak lagi membelokkannya.
:::

## Cari polanya | Kenai benderanya

:::alat martil Lepaskan di saat yang tepat
Lapangan dilihat dari atas. Martilnya berputar pada $x^2 + y^2 = 25$.
misi: datar | Buat lintasannya sejajar sumbu $x$
misi: kena | Kenai bendera di $(7, 1)$
:::

Lihat persamaan lintasannya. Koefisiennya sama dengan koordinat titik lepasnya.

## Kenapa begitu | Satu syarat untuk tiga keadaan

:::svg gambar/tiga-kasus.svg
Yang diketahui berbeda-beda, tetapi jari-jarinya selalu tegak lurus dengan garis singgungnya.
:::

Jarak pusat ke garis singgung selalu $r$. Syarat ini cukup untuk mencari garisnya, apa pun yang diketahui.

## Rumus dan syaratnya | Titik singgung atau gradien

:::rumus Garis singgung lingkaran x² + y² = r²
Titik singgungnya $(x_1, y_1)$:

$$x_1x + y_1y = r^2$$

Gradiennya $m$:

$$y = mx \pm r\sqrt{1 + m^2}$$
:::

Kalau pusatnya $(a, b)$, ganti $x$ dengan $x - a$ dan $y$ dengan $y - b$. Begitu juga $x_1$ dan $y_1$.

## Contoh bertahap | Lihat apa yang diketahui

:::bertahap
### Titik singgungnya diketahui
Tulis garis singgung lingkaran $x^2 + y^2 = 169$ di titik $(5, 12)$.
1. $5^2 + 12^2 = 169$, jadi titik itu memang pada lingkaran.
2. Masukkan ke $x_1x + y_1y = r^2$.
3. $5x + 12y = 169$
### Gradiennya diketahui
Tulis garis singgung lingkaran $x^2 + y^2 = 18$ yang bergradien $-1$.
1. $r = \sqrt{18}$ dan $\sqrt{1 + m^2} = \sqrt{2}$
2. $r\sqrt{1 + m^2} = \sqrt{36} =$ [[6]]
3. Ada dua garis: $y = -x + 6$ dan $y = -x -$ [[6]].
### Dari titik di luar lingkaran
Dari titik $(2, 4)$ ditarik dua garis singgung ke lingkaran $x^2 + y^2 = 2$. Gradien salah satunya 1. Berapa gradien yang satunya?
jawab: 7
keliru: 0,75 | Ruas kanannya $r^2 = 2$, jadi jari-jarinya $\sqrt2$, bukan 2.
keliru: 8 | Itu jumlah kedua gradiennya.
bahas: Garisnya $y - 4 = m(x - 2)$, dan jaraknya ke pusat $\sqrt2$. Jadi $(4 - 2m)^2 = 2(1 + m^2)$, atau $m^2 - 8m + 7 = 0$. Akarnya 1 dan 7.
:::

## Jebakan umum | Periksa letak titiknya

:::jebakan
### Titiknya di luar lingkaran
salah: Garis singgung dari $(5, 1)$ ke $x^2 + y^2 = 13$ adalah $5x + y = 13$
benar: Rumus itu hanya untuk titik pada lingkaran
Garis $5x + y = 13$ menghubungkan kedua titik singgungnya. Namanya garis kutub.
### Hanya satu garis yang ditulis
salah: Gradien $-1$ memberi satu garis singgung
benar: Selalu ada dua garis sejajar, di kedua sisi lingkaran
:::

Soal yang lebih sulit ada di [TKA Matematika Tingkat Lanjut](/TKA SMA/Matematika Tingkat Lanjut/06 Lingkaran#garis-singgung-titik-pada-lingkaran).

## Cek | Uji pemahamanmu

:::cek
Garis singgung lingkaran $x^2 + y^2 = 50$ di titik $(1, -7)$ adalah …

- [ ] $x + 7y = 50$
- [ ] $7x + y = 50$
- [x] $x - 7y = 50$
- [ ] $x - 7y = 5\sqrt{2}$

Petunjuk: Masukkan $x_1 = 1$ dan $y_1 = -7$.
Pembahasan: $1 \cdot x + (-7) \cdot y = 50$, jadi $x - 7y = 50$. Ruas kanannya $r^2$, bukan $r$.
:::

:::cek
Garis singgung lingkaran $(x - 1)^2 + (y + 2)^2 = 25$ di titik $(4, 2)$ adalah …

- [x] $3x + 4y = 20$
- [ ] $4x + 2y = 25$
- [ ] $3x + 4y = 25$
- [ ] $4x - 3y = 10$

Petunjuk: Kurangi semua koordinat dengan koordinat pusatnya.
Pembahasan: $(4 - 1)(x - 1) + (2 + 2)(y + 2) = 25$, jadi $3x + 4y + 5 = 25$ atau $3x + 4y = 20$.
:::

:::cek
Garis singgung lingkaran $x^2 + y^2 = 49$ yang sejajar sumbu $x$ adalah …

- [ ] $x = 7$ dan $x = -7$
- [ ] $y = 49$ dan $y = -49$
- [ ] $y = 7$ saja
- [x] $y = 7$ dan $y = -7$

Petunjuk: Garis yang sejajar sumbu $x$ bergradien nol.
Pembahasan: Dengan $m = 0$, rumusnya menjadi $y = \pm r = \pm 7$. Garis $x = 7$ sejajar sumbu $y$.
:::
