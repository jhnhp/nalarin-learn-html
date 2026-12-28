---
judul: Grafik Fungsi Linear
ringkas: Titik yang jarang, titik yang rapat, lalu garis. Yang berubah bukan rumusnya, tetapi bilangan mana saja yang boleh masuk.
pola: matematika
sampul: gambar/buka-pin.webp
skrip: fungsi
---
## Teka-teki | Titik atau garis?

![Dua papan gabus. Yang kiri berisi lima paku payung, yang kanan paku payung yang sama dihubungkan benang](gambar/buka-pin.webp)

:::svg gambar/titik-dan-garis.svg
Rumus kedua gambar ini sama, yaitu $f(x) = 2x - 1$.
:::

:::tanya
Kenapa gambar yang satu hanya berupa titik, dan yang lain berupa garis?
:::

## Cari polanya | Rapatkan titiknya

:::alat titik-garis Dari titik menjadi garis
Rumusnya $f(x) = 2x - 3$. Ubah isi domainnya, lalu geser $x$ untuk melihat titiknya.
misi: nol | Cari titik yang tepat berada di sumbu x
misi: garis | Buat titiknya menyambung menjadi garis
:::

## Kenapa begitu | Setiap titik satu pasangan

Titik $(x, f(x))$ adalah satu pasangan masukan dan hasil. Domain bilangan bulat memberi titik terpisah. Domain semua bilangan real punya bilangan di antara dua bilangan mana pun, jadi titiknya menyambung.

Garisnya lurus karena setiap $x$ naik 1, hasilnya selalu berubah sama besar.

## Rumus dan syaratnya | Dua titik sudah cukup

:::rumus Grafik $f(x) = ax + b$
- Memotong sumbu $y$ di $(0, b)$.
- Memotong sumbu $x$ saat $f(x) = 0$, yaitu di $x = -\frac{b}{a}$ (kalau $a \ne 0$).
- Naik ke kanan kalau $a > 0$, turun ke kanan kalau $a < 0$.
:::

Untuk menggambar garisnya, cari dua titik lalu hubungkan dengan penggaris. Titik ketiga berguna untuk memeriksa.

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Cari dua titik potongnya
Tentukan titik potong grafik $f(x) = 2x - 4$ dengan kedua sumbu.
1. Sumbu $y$: masukkan $x = 0$. $f(0) = -4$, jadi titiknya $(0, -4)$.
2. Sumbu $x$: hasilnya harus 0. $2x - 4 = 0$, jadi $x = 2$.
3. Titiknya $(2, 0)$. Hubungkan $(0, -4)$ dan $(2, 0)$ dengan garis lurus.
### Garis yang turun
Lengkapi titik potong grafik $f(x) = 6 - 2x$.
1. $f(0) =$ [[6]], jadi garis memotong sumbu $y$ di sana.
2. $6 - 2x = 0$, jadi $x =$ [[3]]
3. Periksa titik lain: $f(1) =$ [[4]]
### Giliranmu
Grafik $f(x) = 3x - 12$ memotong sumbu $x$ di $x$ berapa?
jawab: 4
keliru: -12 | Itu titik potong dengan sumbu $y$, saat $x = 0$.
keliru: -4 | Periksa tandanya: $3x = 12$.
keliru: 0 | Di sumbu $x$ yang bernilai 0 adalah $f(x)$, bukan $x$.
bahas: $3x - 12 = 0$, jadi $3x = 12$ dan $x = 4$.
:::

## Jebakan umum | Sumbu yang tertukar

:::jebakan
### Nol dimasukkan ke tempat yang salah
salah: Titik potong sumbu $x$ dicari dengan $x = 0$
benar: Titik potong sumbu $x$ dicari dengan $f(x) = 0$
Semua titik di sumbu $x$ tingginya 0.
### Titik disambung padahal domainnya bilangan bulat
salah: Grafik harga 1, 2, dan 3 tiket digambar sebagai garis penuh
benar: Grafik harga 1, 2, dan 3 tiket digambar sebagai titik
Tidak ada orang yang membeli 1,5 tiket.
:::

## Cek | Uji pemahamanmu

:::cek
Grafik $f(x) = 5 - x$ melalui titik …

- [x] $(2, 3)$
- [ ] $(3, 8)$
- [ ] $(5, 5)$
- [ ] $(0, -5)$

Petunjuk: Masukkan bilangan pertama ke rumus, lalu cocokkan dengan bilangan kedua.
Pembahasan: $f(2) = 5 - 2 = 3$, jadi $(2, 3)$ dilalui. $f(3) = 2$, $f(5) = 0$, dan $f(0) = 5$.
:::

:::cek
Grafik $f(x) = -4x + 8$ …

- [ ] naik ke kanan dan memotong sumbu $y$ di 8
- [ ] turun ke kanan dan memotong sumbu $y$ di 2
- [x] turun ke kanan dan memotong sumbu $x$ di 2
- [ ] turun ke kanan dan memotong sumbu $x$ di 8

Petunjuk: Lihat tanda $a$, lalu cari $x$ yang membuat hasilnya 0.
Pembahasan: $a = -4$ negatif, jadi garisnya turun. $-4x + 8 = 0$ memberi $x = 2$. Bilangan 8 adalah titik potong dengan sumbu $y$.
:::

:::cek
Grafik $f(x) = 3x - 6$ memotong sumbu $x$ di titik …

- [ ] $(0, -6)$
- [x] $(2, 0)$
- [ ] $(-2, 0)$
- [ ] $(0, 2)$

Petunjuk: Di sumbu $x$, nilai fungsinya 0.
Pembahasan: $3x - 6 = 0$, jadi $x = 2$. Titik $(0, -6)$ ada di sumbu $y$.
:::
