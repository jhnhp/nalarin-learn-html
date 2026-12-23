---
judul: Kemiringan dari Dua Titik
soal: 4
ringkas: Dua titik sudah cukup untuk menentukan seberapa miring sebuah garis, asalkan urutannya tidak tertukar di tengah jalan.
pola: matematika
sampul: gambar/buka-bukit.webp
---
## Teka-teki | Titik mana yang duluan?

![Anak berjalan di lereng dari bendera P di bawah ke bendera Q di atas](gambar/buka-bukit.webp)

Dari P ke Q jalannya naik. Dari Q ke P jalannya turun.

:::tebak urutan
Kemiringan garis dihitung dari P ke Q. Kalau dihitung dari Q ke P, apakah hasilnya berubah?
- Ya, tandanya terbalik
- * Tidak, hasilnya sama
terbukti: Kedua selisihnya sama-sama berganti tanda, jadi hasil baginya tetap.
meleset: Kedua selisihnya memang berganti tanda. Karena keduanya berganti, hasil baginya tetap.
:::

## Cari polanya | Geser kedua titiknya

:::sim sim/dua-titik.html 640 Dua titik, satu kemiringan
Seret kedua titiknya. Buat garis dengan kemiringan 0, lalu buat garis yang tidak punya kemiringan.
:::

## Kenapa begitu | Selisih adalah jarak yang ditempuh

:::svg gambar/dua-titik.svg
Dari P ke Q: 6 ke kanan dan 3 ke atas.
:::

Perubahan mendatar adalah selisih kedua nilai $x$. Perubahan tegak adalah selisih kedua nilai $y$. Jadi segitiganya tidak perlu digambar.

## Rumus dan syaratnya | Selisih $y$ dibagi selisih $x$

:::rumus Kemiringan garis melalui $(x_1, y_1)$ dan $(x_2, y_2)$
$$m = \frac{y_2 - y_1}{x_2 - x_1}$$

Syaratnya $x_1 \ne x_2$. Kalau sama, garisnya tegak.
:::

Kurangkan dengan urutan yang sama di atas dan di bawah.

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Ada koordinat negatif
Tentukan kemiringan garis melalui $(-3, 5)$ dan $(1, -7)$.
1. Selisih $y$: $-7 - 5 = -12$.
2. Selisih $x$: $1 - (-3) = 4$.
3. $m = \frac{-12}{4} = -3$. Negatif, jadi garisnya turun ke kanan.
### Tiga titik segaris?
Apakah $(0, 1)$, $(4, 3)$, dan $(10, 6)$ terletak pada satu garis?
1. Dari titik pertama ke kedua: $\frac{3 - 1}{4 - 0} =$ [[0,5]]
2. Dari titik kedua ke ketiga: $\frac{6 - 3}{10 - 4} =$ [[0,5]]
3. Kemiringannya sama dan titik $(4, 3)$ dipakai bersama. Jadi ketiganya segaris.
### Giliranmu
Garis melalui $(2, 3)$ dan $(6, k)$ mempunyai kemiringan $\frac{5}{2}$. Berapa nilai $k$?
jawab: 13
keliru: 10 | Itu baru selisih $y$-nya. Tambahkan 3.
keliru: 7 | Selisih $x$ adalah 4, jadi $k - 3 = \frac{5}{2} \times 4$.
keliru: -7 | Urutannya sama di atas dan di bawah: $k - 3$ dibagi $6 - 2$.
bahas: $\frac{k - 3}{6 - 2} = \frac{5}{2}$, jadi $k - 3 = 10$ dan $k = 13$.
:::

:::info Catatan buku
Tabel 5.1 di halaman 225 menulis kemiringan garis $y = -2x + 6$ sebagai $\frac{8 - 0}{-1 - 2}$, padahal hasilnya bukan $-2$. Garis itu memotong sumbu $x$ di $(3, 0)$, jadi seharusnya $\frac{8 - 0}{-1 - 3} = -2$.
:::

## Jebakan umum | Urutan dan tanda

:::jebakan
### Urutan di atas dan di bawah berbeda
salah: Dari $(2, 1)$ dan $(8, 4)$: $m = \frac{4 - 1}{2 - 8}$
benar: Dari $(2, 1)$ dan $(8, 4)$: $m = \frac{4 - 1}{8 - 2}$
Titik yang disebut dulu di atas, disebut dulu juga di bawah.
### Mengurangi bilangan negatif
salah: $1 - (-3) = -2$
benar: $1 - (-3) = 4$
Mengurangi bilangan negatif sama dengan menambah.
:::

## Cek | Uji pemahamanmu

:::cek
Kemiringan garis melalui $(-2, -1)$ dan $(6, 5)$ adalah …

- [ ] $\frac43$
- [ ] $-\frac34$
- [ ] $1$
- [x] $\frac34$

Petunjuk: Selisih $y$ adalah $5 - (-1)$ dan selisih $x$ adalah $6 - (-2)$.
Pembahasan: $m = \frac{6}{8} = \frac34$. Hasil $\frac43$ muncul kalau pembagiannya terbalik.
:::

:::cek
Garis melalui $(a, 2)$ dan $(5, 10)$ mempunyai kemiringan 4. Nilai $a$ adalah …

- [ ] $7$
- [x] $3$
- [ ] $2$
- [ ] $-3$

Petunjuk: Perubahan tegaknya 8. Perubahan mendatarnya berapa supaya hasil baginya 4?
Pembahasan: $\frac{10 - 2}{5 - a} = 4$, jadi $5 - a = 2$ dan $a = 3$.
:::

:::cek
Titik $(1, 2)$, $(3, 8)$, dan $(5, p)$ terletak pada satu garis. Nilai $p$ adalah …

- [ ] $10$
- [ ] $12$
- [x] $14$
- [ ] $16$

Petunjuk: Setiap 2 ke kanan, garis itu naik berapa?
Pembahasan: Dari 1 ke 3 garisnya naik 6. Dari 3 ke 5 juga naik 6, jadi $p = 8 + 6 = 14$.
:::
