---
judul: Penyelesaian di Garis Bilangan
soal: 6
ringkas: Satu gambar bisa menunjukkan semua penyelesaian sekaligus. Bulatannya menandai batas, arsirannya menandai arah.
pola: matematika
sampul: gambar/buka-garis.webp
skrip: persamaan
---
## Teka-teki | Ubin mana yang boleh?

![Ubin bernomor −3 sampai 5 di taman. Bendera berdiri di ubin merah nomor 1, ubin 2 sampai 5 hijau, dan seorang anak berjalan di sana](gambar/buka-garis.webp)

Hanya ubin hijau yang boleh diinjak. Bayangkan ubinnya terus bersambung ke kanan.

:::tebak ubin
Pertidaksamaan mana yang cocok dengan ubin hijau?
- $x \ge 1$
- * $x > 1$
- $x < 1$
terbukti: Ubin hijau ada di sebelah kanan 1. Ubin nomor 1 berwarna merah, jadi tidak ikut.
meleset: Ubin hijau ada di sebelah kanan 1, dan ubin nomor 1 sendiri merah. Jadi $x > 1$.
:::

## Cari polanya | Geser batasnya

:::alat garis Garis bilangan
Ganti tanda, himpunan, dan batasnya. Segitiga di atas garis menunjuk bilangan yang sedang diuji.
misi: kiri | Gambarkan $x \le -3$ untuk $x$ bilangan real
misi: tiga | Buat himpunan yang anggotanya hanya 1, 2, dan 3
:::

## Kenapa begitu | Kosong berarti tidak ikut

:::svg gambar/empat-garis.svg
Bulatan kosong: batasnya tidak ikut. Bulatan penuh: batasnya ikut.
:::

Bilangan real memuat semua bilangan di antara 2 dan 3, misalnya 2,1 dan 2,75. Karena itu gambarnya arsiran, bukan titik-titik.

## Rumus dan syaratnya | Menulis himpunannya

:::definisi Himpunan penyelesaian
Himpunan semua bilangan yang membuat kalimatnya benar. Bentuk $\{x \mid x < 4\}$ dibaca "himpunan semua $x$ dengan $x$ kurang dari 4".
:::

| $x$ anggota | Penyelesaian $x < 4$ | Gambarnya |
|---|---|---|
| bilangan real | $\{x \mid x < 4\}$ | arsiran ke kiri |
| bilangan bulat | $\{\ldots, 1, 2, 3\}$ | titik-titik tanpa akhir |
| bilangan asli | $\{1, 2, 3\}$ | tiga titik |

:::info Catatan buku
Halaman 122 menulis $x \le 43$ sebagai $(-\infty, 43)$. Batas 43 ikut, jadi kurung kanannya siku: $(-\infty, 43]$.
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Membaca garis bilangan
gambar: gambar/baca-garis.svg
Pertidaksamaan apa yang ditunjukkan garis bilangan ini?
1. Bulatannya di $-2$ dan penuh, jadi $-2$ ikut.
2. Arsirannya ke kanan, jadi bilangannya lebih besar.
3. Pertidaksamaannya $x \ge -2$.
### Mendaftar anggotanya
Tuliskan himpunan penyelesaian $x < 5$ untuk $x$ bilangan asli.
1. Bilangan asli terkecil adalah [[1]]
2. Bilangan asli terbesar yang kurang dari 5 adalah [[4]]
3. Himpunannya $\{1, 2, 3, 4\}$, banyak anggotanya [[4]]
### Giliranmu
Berapa banyak bilangan bulat yang memenuhi $x > -4$ dan $x \le 3$ sekaligus?
jawab: 7
keliru: 8 | Bilangan $-4$ tidak ikut karena tandanya $>$.
keliru: 6 | Ada yang terlewat. Bilangan 0 dan 3 ikut dihitung.
bahas: Bilangannya $-3$, $-2$, $-1$, 0, 1, 2, dan 3. Semuanya ada 7.
:::

## Jebakan umum | Baca dari hurufnya

:::jebakan
### Arah arsiran mengikuti bentuk tanda
salah: $4 > x$ diarsir ke kanan
benar: $4 > x$ sama dengan $x < 4$, jadi diarsir ke kiri
Baca mulai dari $x$, lalu tentukan arahnya.
### Bilangan di antaranya terlupa
salah: Bilangan real $x > 2$ mulai dari 3
benar: Bilangan real $x > 2$ juga memuat 2,1 dan 2,001
Yang mulai dari 3 adalah bilangan bulat.
:::

## Cek | Uji pemahamanmu

:::cek
Penyelesaian $x \ge 6$ digambar dengan …

- [ ] bulatan kosong di 6, arsiran ke kanan
- [ ] bulatan penuh di 6, arsiran ke kiri
- [x] bulatan penuh di 6, arsiran ke kanan
- [ ] bulatan kosong di 6, arsiran ke kiri

Petunjuk: Apakah 6 ikut? Bilangan yang lebih besar ada di sebelah mana?
Pembahasan: Bilangan 6 ikut, jadi bulatannya penuh. Bilangan yang lebih besar ada di kanan.
:::

:::cek
Himpunan penyelesaian $n \le 6$ untuk $n$ bilangan asli yang genap adalah …

- [ ] $\{0, 2, 4, 6\}$
- [ ] $\{2, 4\}$
- [ ] $\{\ldots, 2, 4, 6\}$
- [x] $\{2, 4, 6\}$

Petunjuk: Bilangan asli mulai dari 1, dan batasnya ikut.
Pembahasan: Bilangan 0 bukan bilangan asli, sedangkan 6 ikut karena tandanya $\le$.
:::

:::cek
Bilangan mana yang memenuhi $x < 0$ untuk $x$ bilangan real, tetapi tidak untuk $x$ bilangan bulat?

- [x] $-1,5$
- [ ] $-3$
- [ ] $0,5$
- [ ] 0

Petunjuk: Cari bilangan negatif yang bukan bilangan bulat.
Pembahasan: $-1,5$ kurang dari 0, tetapi bukan bilangan bulat.
:::
