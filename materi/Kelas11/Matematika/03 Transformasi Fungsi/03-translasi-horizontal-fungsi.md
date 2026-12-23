---
judul: Menggeser ke Kanan dan ke Kiri
soal: 1
ringkas: Kalau jam ramainya mundur satu jam, rumusnya justru memakai tanda kurang. Di sinilah tanda paling sering tertukar.
pola: matematika
sampul: gambar/stasiun.webp
skrip: transformasi
---

## Teka-teki | Jadwal yang mundur satu jam

![Peron pagi hari: penumpang mengantre di samping kereta, dan jam gantung menunjukkan pukul tujuh](gambar/stasiun.webp)

Banyak orang di sebuah stasiun pada pukul $t$ adalah $f(t)$, dan paling ramai pukul 7. Hari ini semua jadwal mundur satu jam, jadi paling ramai pukul 8.

:::tebak jam
Rumus mana yang cocok untuk hari ini?
- $f(t) + 1$
- $f(t + 1)$
- * $f(t - 1)$
- $f(t) - 1$
terbukti: Keadaan pukul 8 hari ini sama dengan keadaan pukul 7 biasanya: $f(8 - 1) = f(7)$.
meleset: Coba masukkan $t = 8$. Hasilnya harus sama dengan puncak biasanya, $f(7)$, jadi rumusnya $f(t - 1)$.
:::

## Cari polanya | Geser, lalu baca tandanya

:::alat samping Geser ke kanan dan ke kiri
Perhatikan kapan isi kurungnya bernilai nol.
misi: empat | Pindahkan puncak parabola ke $x = 4$
misi: lewat | Geser parabola sampai melewati titik $(-5, 4)$
misi: akar | Buat grafik $\sqrt{x}$ berpangkal di $x = -2$
:::

## Kenapa begitu | Nilai yang sama muncul belakangan

:::svg gambar/jam-ramai.svg
Setiap keramaian terjadi satu jam lebih lambat, dengan banyak orang yang sama.
:::

| $x$ | $-1$ | $0$ | $1$ | $2$ | $3$ | $4$ |
|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| $x^2$ | $1$ | $0$ | $1$ | $4$ | $9$ | $16$ |
| $(x - 2)^2$ | $9$ | $4$ | $1$ | $0$ | $1$ | $4$ |

Nilai 0 yang semula di $x = 0$ sekarang muncul di $x = 2$, karena di sanalah isi kurungnya nol. Nilai lain juga pindah 2 satuan ke kanan.

## Rumus dan syaratnya | Bilangan di dalam

:::rumus Pergeseran horizontal
$$y = f(x - h)$$

Kalau $h$ positif, grafiknya pindah $h$ satuan ke kanan. Kalau $h$ negatif, ke kiri. Titik $(p, q)$ pindah ke $(p + h, q)$.
:::

Contohnya, $f(x + 6) = f(x - (-6))$, jadi grafiknya pindah 6 satuan ke **kiri**. Daerah asal dan asimtot tegaknya ikut pindah, sedangkan daerah hasilnya tetap.

## Contoh bertahap | Ganti setiap x

:::bertahap
### Ke kanan
Grafik $y = \sqrt{x}$ digeser 4 satuan ke kanan. Tentukan rumus dan daerah asalnya.
1. Ke kanan 4 berarti $h = 4$, jadi ganti $x$ dengan $x - 4$.
2. Rumusnya $y = \sqrt{x - 4}$.
3. Isi akar tidak boleh negatif, jadi daerah asalnya $x \ge 4$.
### Ke kiri
Grafik $y = \frac1x$ digeser 2 satuan ke kiri.
1. Ke kiri 2 berarti $h =$ [[-2]].
2. $x - (-2) = x + 2$, jadi rumusnya $y = \frac{1}{x + 2}$.
3. Asimtot tegaknya pindah dari $x = 0$ ke $x =$ [[-2]].
### Ikuti satu titik
Titik $(6, 1)$ terletak pada grafik $y = f(x)$. Pada grafik $y = f(x + 10)$, titik itu pindah ke $(n, 1)$. Berapa nilai $n$?
jawab: -4
keliru: 16 | Tanda tambah di dalam kurung menggeser ke kiri.
keliru: 4 | $6 - 10$ hasilnya negatif.
bahas: Isi kurungnya harus 6 lagi: $n + 10 = 6$, jadi $n = -4$.
:::

## Jebakan umum | Tanda yang tertukar

:::jebakan
### Tandanya dibaca apa adanya
salah: $(x + 7)^2$ adalah $x^2$ yang digeser 7 ke kanan
benar: $(x + 7)^2$ adalah $x^2$ yang digeser 7 ke kiri
Puncaknya di tempat isi kurungnya nol, yaitu $x = -7$.
### Hanya satu x yang diganti
salah: $x^2 + 5x$ digeser 1 ke kanan menjadi $(x - 1)^2 + 5x$
benar: $x^2 + 5x$ digeser 1 ke kanan menjadi $(x - 1)^2 + 5(x - 1)$
:::

## Cek | Uji pemahamanmu

:::cek
Grafik $y = 3^x$ digeser 4 satuan ke kiri. Rumusnya menjadi …

- [ ] $y = 3^x - 4$
- [ ] $y = 3^{x - 4}$
- [x] $y = 3^{x + 4}$
- [ ] $y = 3^x + 4$

Petunjuk: Ke kiri berarti $h$ negatif.
Pembahasan: $h = -4$, jadi $x$ diganti dengan $x + 4$. Pilihan yang bilangannya di luar pangkat menggeser ke atas atau ke bawah.
:::

:::cek
Grafik $y = |x + 8|$ didapat dari $y = |x|$ dengan menggeser 8 satuan ke …

- [x] kiri
- [ ] kanan
- [ ] atas
- [ ] bawah

Petunjuk: Di $x$ berapa isi nilai mutlaknya nol?
Pembahasan: $x + 8 = 0$ di $x = -8$, jadi sudutnya pindah dari 0 ke $-8$.
:::

:::cek
Suhu di Kota A pada pukul $t$ adalah $S(t)$. Kota B selalu mengalami suhu yang sama dua jam **lebih awal**. Suhu Kota B pada pukul $t$ adalah …

- [ ] $S(t - 2)$
- [ ] $S(t) - 2$
- [ ] $S(t) + 2$
- [x] $S(t + 2)$

Petunjuk: Suhu Kota B pada pukul 10 sama dengan suhu Kota A pada pukul berapa?
Pembahasan: Suhu Kota B pada pukul 10 sama dengan suhu Kota A pada pukul 12, yaitu $S(10 + 2)$. Grafiknya bergeser 2 jam ke kiri.
:::
