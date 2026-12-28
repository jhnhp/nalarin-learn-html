---
judul: Menjumlahkan Tanpa Akhir
soal: 6
ringkas: Potong persegi menjadi dua, lalu potong sisanya, dan jangan pernah berhenti. Jumlahnya tetap tidak melewati satu persegi.
pola: matematika
sampul: gambar/persegi-potong.webp
skrip: barisan
---

## Teka-teki | Persegi yang tidak pernah habis

![Persegi yang tersusun dari potongan setengah, seperempat, seperdelapan, dan seterusnya, di sebelah gunting](gambar/persegi-potong.webp)

Potong persegi menjadi dua. Simpan satu, lalu potong yang lain menjadi dua lagi. Lakukan terus.

:::tanya
Kalau potongannya ditambahkan tanpa akhir, apakah jumlahnya juga menjadi tak terhingga?
:::

:::tebak jumlah
Jumlah $\frac12 + \frac14 + \frac18 + \dots$ adalah …
- tak terhingga, karena sukunya tidak pernah habis
- * tepat 1, yaitu seluruh perseginya
- tidak bisa dihitung
terbukti: Benar. Semua potongan berasal dari satu persegi, dan sisanya makin mendekati nol.
meleset: Semua potongan berasal dari satu persegi, jadi jumlahnya tidak mungkin lebih dari 1.
:::

## Cari polanya | Mendekati batas

:::alat sisa Tambahkan sukunya
Suku pertamanya 1. Garis hijau adalah batas jumlahnya.
misi: dekat | Dengan rasio 0,5, tambahkan suku sampai sisanya kurang dari 0,01
misi: lima | Cari rasio yang batas jumlahnya 5
misi: lepas | Cari rasio yang jumlahnya tidak punya batas, lalu jumlahkan 20 suku
:::

## Kenapa begitu | Pangkatnya habis menjadi nol

Lihat rumus $S_n = \frac{a(1 - r^n)}{1 - r}$. Kalau $r = \frac12$, maka $r^{10}$ sudah kurang dari seperseribu. Makin besar $n$, makin dekat $r^n$ ke nol, jadi yang tersisa hanya $\frac{a}{1 - r}$.

## Rumus dan syaratnya | Hanya kalau sukunya mengecil

:::rumus Deret geometri tak hingga
$$S_\infty = \frac{a}{1 - r}$$

Hanya berlaku untuk $-1 < r < 1$ (**konvergen**). Kalau tidak, deretnya **divergen** dan tidak punya jumlah.
:::

## Contoh bertahap | Periksa rasionya dulu

:::bertahap
### Rasio positif
Hitung $18 + 6 + 2 + \dots$
1. $r = \frac{6}{18} = \frac13$, jadi deretnya konvergen.
2. $S_\infty = \dfrac{18}{1 - \frac13} = 18 \times \frac32 = 27$.
### Rasio negatif
Hitung $20 - 10 + 5 - \dots$
1. Rasionya [[-0,5]].
2. $1 - r = 1 + 0,5 =$ [[1,5]].
3. $S_\infty = \frac{20}{1,5}$, kira-kira [[13,3]].
### Rasionya dicari
Suku pertama deret tak hingga adalah 15, dan jumlahnya 60. Berapa rasionya? Tulis dalam bentuk desimal.
jawab: 0,75
keliru: 0,25 | 0,25 adalah $1 - r$.
keliru: 4 | Yang dicari $1 - r = \frac{15}{60}$, bukan kebalikannya.
bahas: $1 - r = \frac{15}{60} = 0,25$, jadi $r = 0,75$.
:::

:::nyata
### Desimal yang berulang
ikon: kalkulator
$0,777\dots = 0,7 + 0,07 + 0,007 + \dots$ adalah deret geometri dengan $a = 0,7$ dan $r = 0,1$. Jumlahnya $\frac{0,7}{0,9} = \frac79$, jadi desimal berulang selalu bisa ditulis sebagai pecahan.
:::

## Jebakan umum | Rumus yang dipaksakan

:::jebakan
### Rasionya lebih dari 1
salah: Jumlah $1 + 2 + 4 + \dots$ adalah $-1$, dari $\frac{1}{1 - 2}$
benar: $1 + 2 + 4 + \dots$ divergen
Jumlah bilangan positif tidak mungkin negatif.
### Rasionya terbalik
salah: $24 + 18 + \dots$ rasionya $\frac{24}{18}$
benar: $24 + 18 + \dots$ rasionya $\frac{18}{24} = \frac34$
:::

## Cek | Uji pemahamanmu

:::cek
Jumlah $10 + 8 + 6,4 + \dots$ adalah …

- [ ] 24,4
- [ ] 12,5
- [x] 50
- [ ] tak terhingga

Petunjuk: Rasionya 0,8.
Pembahasan: $\frac{10}{1 - 0,8} = \frac{10}{0,2} = 50$.
:::

:::cek
Deret yang konvergen adalah …

- [ ] $2 + 3 + 4,5 + \dots$
- [ ] $5 + 5 + 5 + \dots$
- [ ] $1 - 2 + 4 - \dots$
- [x] $9 - 3 + 1 - \dots$

Petunjuk: Rasionya harus di antara $-1$ dan 1.
Pembahasan: Rasio $9 - 3 + 1 - \dots$ adalah $-\frac13$. Yang lain rasionya 1,5, lalu 1, lalu $-2$.
:::

:::cek
Bentuk pecahan dari $0,454545\dots$ adalah …

- [x] $\frac{5}{11}$
- [ ] $\frac{9}{20}$
- [ ] $\frac{4}{9}$
- [ ] $\frac{45}{100}$

Petunjuk: Suku pertamanya 0,45 dan rasionya 0,01.
Pembahasan: $\frac{0,45}{0,99} = \frac{45}{99} = \frac{5}{11}$.
:::
