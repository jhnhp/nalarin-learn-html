---
judul: Garis dari Satu Titik dan Kemiringan
soal: 7
ringkas: Satu paku saja belum cukup menahan sebuah garis, karena garisnya masih bisa berputar. Yang menguncinya adalah kemiringan.
pola: matematika
sampul: gambar/buka-paku.webp
skrip: garis
---
## Teka-teki | Garis yang masih bisa berputar

![Penggaris kayu ditahan satu paku payung di tengahnya sehingga bisa berputar](gambar/buka-paku.webp)

Penggaris ini hanya ditahan satu paku.

:::tebak banyak
Ada berapa garis lurus yang melalui satu titik?
- 1
- 2
- * Tak terhingga
terbukti: Garisnya bisa diputar sesuka hati. Tiap kemiringan memberi garis yang berbeda.
meleset: Coba putar garisnya di alat. Semua garis itu melalui paku yang sama.
:::

## Cari polanya | Putar garis pada paku

:::alat paku Garis pada satu paku
Pakunya di titik (2, 1). Atur kemiringannya sampai garis melewati titik jingga.
misi: a | Lewatkan garis ke titik A
misi: b | Lewatkan garis ke titik B
:::

## Kenapa begitu | Kemiringan dihitung dari paku

Ambil titik $(x, y)$ mana pun di garis itu. Kemiringannya dari paku $(2, 1)$ harus selalu $m$:

$$\frac{y - 1}{x - 2} = m$$

Kalikan kedua ruas dengan $x - 2$, maka $y - 1 = m(x - 2)$. Itulah persamaan garisnya.

## Rumus dan syaratnya | Satu titik dan satu kemiringan

:::rumus Garis melalui $(x_1, y_1)$ dengan kemiringan $m$
$$y - y_1 = m(x - x_1)$$
:::

Cara lain: tulis $y = mx + c$, masukkan titiknya, lalu cari $c$. Hasilnya sama.

:::contoh Cara mencari $c$
Tentukan persamaan garis melalui $(4, -3)$ dengan kemiringan 2.

1. Tulis $y = 2x + c$.
2. Masukkan titiknya: $-3 = 2 \times 4 + c$.
3. $-3 = 8 + c$, jadi $c = -11$.
4. Persamaannya $y = 2x - 11$.

Jawaban: $y = 2x - 11$
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Pakai rumus
Tentukan persamaan garis melalui $(3, 4)$ dengan kemiringan 5.
1. Masukkan ke rumus: $y - 4 = 5(x - 3)$.
2. Kalikan ke dalam kurung: $y - 4 = 5x - 15$.
3. Tambah 4 di kedua ruas: $y = 5x - 11$.
4. Periksa: untuk $x = 3$, $y = 15 - 11 = 4$.
### Koordinat negatif
Garis melalui $(-2, 6)$ dengan kemiringan $-3$. Lengkapi $y = mx + c$.
1. $y - 6 = -3(x + 2)$
2. $y - 6 = -3x -$ [[6]]
3. $y = -3x +$ [[0]]
### Giliranmu
Garis dengan kemiringan $\frac12$ melalui $(6, 5)$. Di $y$ berapa garis itu memotong sumbu $y$?
jawab: 2
keliru: 8 | Periksa tandanya: $5 = 3 + c$.
keliru: 5 | Itu nilai $y$ saat $x = 6$, bukan saat $x = 0$.
keliru: -1 | Masukkan $x = 6$ ke $\frac12 x$, hasilnya 3.
bahas: $5 = \frac12 \times 6 + c$, jadi $c = 2$. Garisnya $y = \frac12 x + 2$.
:::

:::info Catatan buku
Tabel 5.2 di halaman 229 mencantumkan garis melalui $(1, 1)$ dengan kemiringan 0 sebagai $y = -1$. Garis itu mendatar setinggi 1, jadi yang benar $y = 1$.
:::

## Jebakan umum | Tanda di dalam kurung

:::jebakan
### Tanda koordinat negatif
salah: Melalui $(-2, 6)$: $y - 6 = m(x - 2)$
benar: Melalui $(-2, 6)$: $y - 6 = m(x + 2)$
$x - (-2)$ menjadi $x + 2$.
### Kemiringan hanya dikalikan ke $x$
salah: $5(x - 3) = 5x - 3$
benar: $5(x - 3) = 5x - 15$
Semua yang di dalam kurung ikut dikalikan.
:::

## Cek | Uji pemahamanmu

:::cek
Persamaan garis melalui $(5, 2)$ dengan kemiringan $-1$ adalah …

- [ ] $y = -x - 3$
- [x] $y = -x + 7$
- [ ] $y = -x + 3$
- [ ] $y = x - 3$

Petunjuk: Masukkan $(5, 2)$ ke $y = -x + c$.
Pembahasan: $2 = -5 + c$, jadi $c = 7$. Periksa: $-5 + 7 = 2$.
:::

:::cek
Garis $y - 8 = 3(x + 4)$ pasti melalui titik …

- [ ] $(4, 8)$
- [ ] $(4, -8)$
- [ ] $(8, -4)$
- [x] $(-4, 8)$

Petunjuk: Cocokkan dengan $y - y_1 = m(x - x_1)$. Kapan isi kurungnya menjadi 0?
Pembahasan: $x + 4 = x - (-4)$, jadi $x_1 = -4$ dan $y_1 = 8$. Saat $x = -4$, ruas kanan 0 dan $y = 8$.
:::

:::cek
Garis mendatar melalui $(-2, 5)$ mempunyai persamaan …

- [x] $y = 5$
- [ ] $x = -2$
- [ ] $y = 5x$
- [ ] $y = -2x$

Petunjuk: Di garis mendatar, nilai mana yang tidak berubah?
Pembahasan: Kemiringannya 0, jadi $y$ selalu 5. Garis $x = -2$ juga melalui titik itu, tetapi tegak.
:::
