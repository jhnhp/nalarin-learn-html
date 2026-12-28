---
judul: Garis Tegak Lurus
soal: 11, 16
ringkas: Putar sebuah garis 90 derajat. Kemiringannya bukan sekadar berganti tanda, dan segitiga kecil bisa menunjukkan kenapa.
pola: matematika
sampul: gambar/buka-kincir.webp
skrip: garis
---
## Teka-teki | Diputar seperempat lingkaran

![Kincir angin dengan empat baling-baling yang saling tegak lurus](gambar/buka-kincir.webp)

Baling-baling biru dan jingga pada kincir ini saling tegak lurus.

:::tebak putar
Garis dengan kemiringan 2 diputar $90^\circ$. Berapa kemiringan barunya?
- $-2$
- $\frac12$
- * $-\frac12$
terbukti: Angkanya terbalik dan tandanya berganti.
meleset: Yang benar $-\frac12$. Angkanya terbalik **dan** tandanya berganti. Buktikan di alat.
:::

## Cari polanya | Putar segitiganya

:::alat siku Segitiga yang diputar
Atur segitiga biru, lalu putar salinannya sampai $90^\circ$.
misi: tiga | Mulai dari kemiringan 3
misi: negatif | Mulai dari kemiringan $-\frac32$
misi: datar | Mulai dari garis mendatar
:::

## Kenapa begitu | Mendatar menjadi tegak

:::svg gambar/putar-siku.svg
Sisi mendatar 3 menjadi sisi tegak 3. Sisi tegak 2 menjadi mendatar 2 ke kiri.
:::

Sisi mendatar dan sisi tegak bertukar peran, jadi pecahannya terbalik. Salah satu arahnya juga berbalik, jadi tandanya berganti. Dari $\frac{2}{3}$ menjadi $-\frac{3}{2}$.

## Rumus dan syaratnya | Hasil kalinya $-1$

:::rumus Syarat dua garis tegak lurus
$$m_1 \times m_2 = -1$$

$$m_2 = -\frac{1}{m_1}$$

Garis mendatar tegak lurus dengan garis tegak. Rumus ini tidak dipakai untuk pasangan itu, karena garis tegak tidak punya kemiringan.
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Garis tegak lurus melalui sebuah titik
Tentukan garis melalui $(6, 1)$ yang tegak lurus dengan $y = 3x - 4$.
1. Kemiringan garis yang diketahui 3, jadi kemiringan garis baru $-\frac13$.
2. Tulis $y = -\frac13 x + c$ dan masukkan $(6, 1)$.
3. $1 = -2 + c$, jadi $c = 3$.
4. Garisnya $y = -\frac13 x + 3$.
### Periksa sudutnya
Diketahui $A(1, 2)$, $B(5, 4)$, dan $C(3, 8)$. Apakah sudut di $B$ siku-siku?
1. Kemiringan $AB$: $\frac{4 - 2}{5 - 1} =$ [[0,5]]
2. Kemiringan $BC$: $\frac{8 - 4}{3 - 5} =$ [[-2]]
3. Hasil kalinya [[-1]], jadi $AB$ dan $BC$ tegak lurus. Sudut $B$ siku-siku.
### Giliranmu
Garis $5x + ky = 10$ tegak lurus dengan $y = \frac35 x$. Berapa nilai $k$?
jawab: 3
keliru: -3 | Kemiringan garis pertama $-\frac{5}{k}$. Tandanya sudah negatif.
keliru: 25 | Hasil kali kedua kemiringan harus $-1$, bukan $\frac{3}{25}$.
keliru: 0,33 | Dari $\frac{5}{k} = \frac{5}{3}$, didapat $k = 3$.
bahas: Garis kedua punya kemiringan $\frac35$, jadi garis pertama harus $-\frac53$. Kemiringan $5x + ky = 10$ adalah $-\frac{5}{k}$, sehingga $k = 3$.
:::

## Jebakan umum | Hanya satu yang diubah

:::jebakan
### Hanya tandanya yang diganti
salah: Garis yang tegak lurus dengan $m = 4$ punya $m = -4$
benar: Garis yang tegak lurus dengan $m = 4$ punya $m = -\frac14$
$4 \times (-4) = -16$, bukan $-1$.
### Hanya pecahannya yang dibalik
salah: Garis yang tegak lurus dengan $m = \frac25$ punya $m = \frac52$
benar: Garis yang tegak lurus dengan $m = \frac25$ punya $m = -\frac52$
Dua garis yang sama-sama naik ke kanan tidak mungkin tegak lurus.
:::

## Cek | Uji pemahamanmu

:::cek
Garis yang tegak lurus dengan $x - 4y = 8$ mempunyai kemiringan …

- [ ] $\frac14$
- [ ] $4$
- [x] $-4$
- [ ] $-\frac14$

Petunjuk: Cari dulu kemiringan $x - 4y = 8$.
Pembahasan: $y = \frac14 x - 2$, jadi kemiringannya $\frac14$. Garis yang tegak lurus punya $m = -4$, karena $\frac14 \times (-4) = -1$.
:::

:::cek
Garis $k$ melalui $(0, 3)$ dan $(2, 9)$. Garis yang tegak lurus dengan $k$ adalah …

- [ ] $y = 3x + 1$
- [x] $x + 3y = 6$
- [ ] $y = -3x + 2$
- [ ] $x - 3y = 6$

Petunjuk: Kemiringan $k$ adalah $\frac{9 - 3}{2 - 0}$.
Pembahasan: Kemiringan $k$ adalah 3, jadi yang dicari $-\frac13$. $x + 3y = 6$ menjadi $y = -\frac13 x + 2$.
:::

:::cek
Garis melalui $(0, 0)$ yang tegak lurus dengan $y = -\frac15 x + 2$ adalah …

- [ ] $y = -5x$
- [ ] $y = \frac15 x$
- [ ] $y = 5x + 2$
- [x] $y = 5x$

Petunjuk: Balik pecahannya dan ganti tandanya. Lalu periksa titiknya.
Pembahasan: Kemiringannya 5 dan garisnya melalui $(0, 0)$, jadi $y = 5x$. Garis $y = 5x + 2$ juga tegak lurus, tetapi tidak melalui titik itu.
:::
