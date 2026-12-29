---
judul: Dua Dadu
soal: 4, 9, 15, 19
ringkas: Sebelas perahu bernomor 2 sampai 12 berlomba memakai dua dadu. Nomor berapa yang kamu pilih?
pola: matematika
sampul: gambar/balap-perahu.webp
skrip: peluang
---
## Teka-teki | Balap sebelas perahu

![Sebelas perahu mainan bernomor 2 sampai 12 di garis mulai, dan dua dadu](gambar/balap-perahu.webp)

Dua dadu dilempar berulang kali. Perahu yang nomornya sama dengan jumlah mata dadu maju satu langkah.

:::tebak perahu
Perahu mana yang paling mungkin menang?
- Nomor 2
- * Nomor 7
- Nomor 12
- Semuanya sama
terbukti: Jumlah 2 hanya muncul dari 1 dan 1. Jumlah 7 bisa muncul dari lebih banyak pasangan daripada jumlah lainnya.
meleset: Jumlah 2 hanya muncul dari 1 dan 1, dan jumlah 12 hanya dari 6 dan 6. Jumlah 7 bisa muncul dari lebih banyak pasangan daripada jumlah lainnya.
:::

## Cari polanya | Balapkan, lalu hitung pasangannya

:::alat balap Adakan balapannya
Perahu yang lebih dulu maju 10 langkah menang.
misi: satu | Selesaikan satu balapan
misi: menang | Menangkan satu balapan dengan perahumu
misi: lima | Kumpulkan lima pemenang. Nomor berapa saja yang menang?
:::

:::alat tabel Warnai kejadiannya
Setiap sel adalah satu hasil, dan peluangnya sama.
misi: delapan | Tandai semua hasil yang jumlahnya 8
misi: lima | Tandai semua hasil yang jumlahnya kurang dari 5
misi: gabung | Tandai semua hasil yang kembar atau jumlahnya 8
:::

## Kenapa begitu | Makin ke tengah, jajarannya makin panjang

:::svg gambar/tabel-jumlah.svg
Jumlah yang sama berjajar miring. Jumlah 3 punya 2 sel, jumlah 6 punya 5 sel, dan jumlah 11 punya 2 sel.
:::

## Rumus dan syaratnya | Bagi dengan 36

:::rumus Peluang pada dua dadu
$$P(A) = \frac{n(A)}{36}$$
Yang sama mungkin adalah 36 pasangannya, bukan 11 jumlahnya.
:::

Untuk kejadian "$A$ atau $B$", hitung setiap sel satu kali saja. Sel $(4, 4)$ kembar dan juga berjumlah 8, tetapi tidak dihitung dua kali.

## Contoh bertahap | Selisih, hasil kali, dan mata 6

:::bertahap
### Selisihnya 3
Dua dadu dilempar. Berapa peluang selisih kedua matanya 3?
1. Pasangannya $(1, 4)$, $(2, 5)$, $(3, 6)$, dan kebalikannya, jadi ada 6.
2. Peluangnya $\frac{6}{36} = \frac{1}{6}$.
### Hasil kalinya 12
Dua dadu dilempar. Berapa peluang hasil kali kedua matanya 12?
1. Pasangannya $(2, 6)$, $(3, 4)$, dan kebalikannya, jadi ada [[4]].
2. Peluangnya $\frac{4}{36}$, yaitu 1 dari [[9]].
### Giliranmu
Dua dadu dilempar. Berapa banyak dari 36 hasilnya yang memuat paling sedikit satu mata 6?
jawab: 11
keliru: 12 | Pasangan $(6, 6)$ terhitung dua kali.
keliru: 6 | Baru satu dadu yang dihitung.
keliru: 10 | Pasangan $(6, 6)$ juga memuat mata 6.
bahas: Baris mata 6 dan kolom mata 6 masing-masing berisi 6 sel. Sel $(6, 6)$ ada di keduanya, jadi $6 + 6 - 1 = 11$.
:::

## Jebakan umum | Jumlahnya tidak sama mungkin

:::jebakan
### Dibagi sebelas
salah: Ada 11 jumlah, jadi peluang jumlah 3 adalah $\frac{1}{11}$
benar: Jumlah 3 muncul dari 2 pasangan, jadi peluangnya $\frac{2}{36} = \frac{1}{18}$
Jumlah 3 lebih jarang muncul daripada jumlah 6.
### Kebalikannya terlewat
salah: Selisih 5 hanya dari $(1, 6)$
benar: Selisih 5 dari $(1, 6)$ dan $(6, 1)$
Merah 1 putih 6 berbeda dengan merah 6 putih 1.
:::

## Cek | Uji pemahamanmu

:::cek
Dua dadu dilempar. Peluang kedua matanya ganjil adalah …

- [ ] $\frac{1}{2}$
- [ ] $\frac{1}{3}$
- [x] $\frac{1}{4}$
- [ ] $\frac{1}{6}$

Petunjuk: Setiap dadu punya 3 mata ganjil.
Pembahasan: Pasangan yang keduanya ganjil ada $3 \times 3 = 9$, jadi peluangnya $\frac{9}{36} = \frac{1}{4}$.
:::

:::cek
Dadu merah dan dadu putih dilempar. Peluang mata dadu merah lebih besar daripada mata dadu putih adalah …

- [ ] $\frac{1}{2}$
- [x] $\frac{5}{12}$
- [ ] $\frac{7}{12}$
- [ ] $\frac{5}{36}$

Petunjuk: Buang dulu pasangan yang kembar.
Pembahasan: Dari 36 hasil, 6 di antaranya kembar. Sisanya 30, dan separuhnya merah lebih besar, yaitu 15. Peluangnya $\frac{15}{36} = \frac{5}{12}$.
:::

:::cek
Dua dadu dilempar. Peluang matanya kembar atau hasil kalinya 4 adalah …

- [x] $\frac{2}{9}$
- [ ] $\frac{1}{4}$
- [ ] $\frac{1}{6}$
- [ ] $\frac{1}{12}$

Petunjuk: Pasangan $(2, 2)$ termasuk keduanya.
Pembahasan: Yang kembar ada 6. Yang hasil kalinya 4 ada 3, yaitu $(1, 4)$, $(2, 2)$, dan $(4, 1)$. Pasangan $(2, 2)$ dihitung sekali, jadi $6 + 3 - 1 = 8$ dan peluangnya $\frac{8}{36} = \frac{2}{9}$.
:::
