---
judul: Separuh Bidang
soal: 2, 3, 4, 6
ringkas: Uang jajanmu terbatas, tetapi pilihannya banyak. Semua pilihan yang cukup ternyata berkumpul di satu sisi garis.
pola: matematika
sampul: gambar/donat-susu.webp
skrip: sistem-linear
---

## Teka-teki | Uang Rp24.000 di kantin

![Donat dan susu kotak di meja kantin, dengan beberapa lembar uang mainan](gambar/donat-susu.webp)

Satu donat Rp4.000 dan satu susu Rp3.000. Uangmu Rp24.000, dan boleh bersisa.

:::tebak cukup
Mana yang **tidak** cukup dibeli?
- 3 donat dan 4 susu
- * 5 donat dan 2 susu
- 2 donat dan 5 susu
terbukti: Lima donat dan dua susu Rp26.000.
meleset: Yang tidak cukup 5 donat dan 2 susu, yaitu Rp26.000. Dua pilihan lain Rp24.000 dan Rp23.000.
:::

## Cari polanya | Tandai yang cukup dan yang tidak

:::alat jajan Belanja di kantin
Hijau berarti cukup, merah berarti kurang.
misi: habis | Tandai satu pilihan yang menghabiskan uangnya
misi: kurang | Tandai satu pilihan yang uangnya kurang
misi: lima | Tandai lima pilihan yang cukup
:::

Titik yang menghabiskan uang berbaris di satu garis. Titik hijau lainnya ada di satu sisi.

## Kenapa begitu | Garis sebagai batas

Di garis $4x + 3y = 24$, uangnya tepat habis. Ke satu sisi belanjanya makin murah, ke sisi lain makin mahal. Jadi hanya satu sisi yang memenuhi.

## Rumus dan syaratnya | Gambar, uji, arsir

:::alur Menggambar daerah penyelesaian
Ganti tandanya dengan =, lalu cari titik potong kedua sumbu
Gambar garisnya
**Uji satu titik di luar garis, paling mudah (0, 0)**
- Hasilnya benar: arsir sisi yang memuat titik itu
- Hasilnya salah: arsir sisi seberangnya
:::

Tanda $\leq$ dan $\geq$ digambar dengan garis utuh, karena titik di garis ikut memenuhi. Tanda $<$ dan $>$ digambar dengan garis putus-putus.

Titik potong sumbu $x$ dicari dengan $y = 0$, dan titik potong sumbu $y$ dengan $x = 0$.

:::tips Kalau y sudah sendirian
$y \geq mx + c$ berarti daerah **di atas** garis, dan $y \leq mx + c$ daerah **di bawah** garis.
:::

:::alat garis-batas Atas atau bawah
misi: bawah | Arsir daerah di bawah $y = -x + 3$, termasuk garisnya
misi: atas | Arsir daerah di atas $y = x - 2$, tanpa garisnya
:::

## Contoh bertahap | Titik potong, lalu uji

:::bertahap
### Memuat titik asal
Gambarkan $5x + 2y \leq 20$.
1. Untuk $y = 0$: $5x = 20$, jadi titiknya $(4, 0)$.
2. Untuk $x = 0$: $2y = 20$, jadi titiknya $(0, 10)$. Garisnya utuh.
3. Uji $(0, 0)$: $0 \leq 20$ benar, jadi arsir sisi yang memuat $(0, 0)$.
### Tidak memuat titik asal
Gambarkan $3x - 4y \geq 12$.
1. Garisnya memotong sumbu $x$ di $x =$ [[4]].
2. Garisnya memotong sumbu $y$ di $y =$ [[-3]].
3. Uji $(0, 0)$: $0 \geq 12$ [[salah|tidak benar]].
4. Jadi yang diarsir sisi yang [[tidak]] memuat $(0, 0)$.
### Bilangan bulat terbesar
Titik $(3, y)$ memenuhi $2x + 5y \leq 31$. Berapa nilai bulat $y$ yang terbesar?
jawab: 5
keliru: 6 | $2 \times 3 + 5 \times 6 = 36$, sudah lewat 31.
keliru: 25 | Itu nilai $5y$. Bagi dengan 5.
bahas: $6 + 5y \leq 31$, jadi $5y \leq 25$ dan $y \leq 5$.
:::

## Jebakan umum | Sisi yang terbalik

:::jebakan
### Kurang dari dikira selalu di bawah
salah: Tanda "kurang dari" pasti berarti daerah di bawah garis
benar: Sendirikan $y$ dulu, atau uji satu titik
Contohnya $x - y \leq 2$ sama dengan $y \geq x - 2$, jadi daerahnya di atas garis.
### Membagi dengan bilangan negatif
salah: Setelah dibagi bilangan negatif, tandanya tetap
benar: $-2y \leq 6$, jadi $y \geq -3$
Tandanya berbalik kalau kedua ruas dibagi bilangan negatif.
### Menguji titik yang ada di garis
salah: Menguji $2x - y \leq 0$ dengan $(0, 0)$
benar: Pakai titik lain, misalnya $(1, 0)$
:::

## Cek | Uji pemahamanmu

:::cek
Titik yang memenuhi $3x - 2y > 6$ adalah …

- [x] $(4, 1)$
- [ ] $(2, 0)$
- [ ] $(0, -2)$
- [ ] $(3, 2)$

Petunjuk: Hitung ruas kirinya untuk setiap titik.
Pembahasan: $12 - 2 = 10$, lebih dari 6. Titik $(2, 0)$ menghasilkan tepat 6, jadi berada di garis dan tidak termasuk.
:::

:::cek
Garis batas $4x - 5y \leq 20$ memotong sumbu $y$ di …

- [ ] $(5, 0)$
- [x] $(0, -4)$
- [ ] $(0, 4)$
- [ ] $(-4, 0)$

Petunjuk: Di sumbu $y$, nilai $x$ adalah 0.
Pembahasan: $-5y = 20$, jadi $y = -4$. Titik $(5, 0)$ adalah titik potong sumbu $x$.
:::

:::cek
Daerah di bawah garis putus-putus $y = 3x - 2$ ditulis …

- [ ] $y \leq 3x - 2$
- [ ] $y > 3x - 2$
- [ ] $x < 3y - 2$
- [x] $y < 3x - 2$

Petunjuk: Garis putus-putus berarti titik di garis tidak ikut.
Pembahasan: Di bawah garis, nilai $y$ lebih kecil. Garisnya tidak ikut, jadi tandanya $<$, bukan $\leq$.
:::
