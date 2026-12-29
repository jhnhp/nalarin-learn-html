---
judul: Semua yang Mungkin Terjadi
soal: 1, 5
ringkas: Tiga belas anak mengantre es krim. Mungkinkah bulan lahir mereka berbeda semua?
pola: matematika
sampul: gambar/antre-es.webp
skrip: peluang
---
## Teka-teki | Tiga belas anak mengantre

![Tiga belas anak mengantre di depan gerobak es krim](gambar/antre-es.webp)

Kamu tidak tahu tanggal lahir satu pun dari mereka.

:::tebak bulan
Kejadian "ada dua anak yang lahir di bulan yang sama" …
- mustahil
- mungkin terjadi, mungkin tidak
- * pasti terjadi
terbukti: Bulan hanya ada 12. Walaupun 12 anak lahir di bulan yang berbeda-beda, anak ke-13 pasti mengulang salah satunya.
meleset: Bagikan bulan yang berbeda kepada 12 anak. Semua bulan sudah terpakai, jadi anak ke-13 pasti mengulang salah satunya.
:::

## Cari polanya | Dari mustahil sampai pasti

:::alat kejadian Rakit kejadianmu
Dadu berbingkai biru adalah hasil yang termasuk kejadianmu.
misi: mustahil | Buat kejadian yang mustahil
misi: pasti | Buat kejadian yang pasti terjadi
misi: dua | Buat tiga kejadian berbeda yang masing-masing berisi 2 hasil
:::

## Kenapa begitu | Dua belas kotak, tiga belas anak

:::svg gambar/bulan.svg
Setiap kotak bulan sudah terisi satu anak. Ke mana pun anak ke-13 masuk, ia berdua di sana.
:::

## Rumus dan syaratnya | Nama untuk setiap bagiannya

:::definisi Percobaan, ruang sampel, kejadian
**Percobaan** adalah kegiatan yang hasilnya belum pasti, misalnya memutar roda merah, kuning, dan biru.

**Ruang sampel** adalah himpunan semua hasil yang mungkin: $S = \{\text{merah}, \text{kuning}, \text{biru}\}$. Setiap anggotanya disebut **titik sampel**.

**Kejadian** adalah himpunan sebagian hasil itu. "Bukan merah" berarti $A = \{\text{kuning}, \text{biru}\}$.
:::

Banyak anggotanya ditulis $n(S) = 3$ dan $n(A) = 2$. Kejadian yang mustahil tidak punya anggota. Kejadian yang pasti berisi semua hasil.

## Contoh bertahap | Dari daftar ke kejadian

:::bertahap
### Kartu huruf
Huruf-huruf pada kata JERUK ditulis di lima kartu. Satu kartu diambil. Tentukan ruang sampelnya dan kejadian "huruf vokal".
1. Semua hasil yang mungkin: $S = \{J, E, R, U, K\}$, jadi $n(S) = 5$.
2. Yang vokal: $A = \{E, U\}$, jadi $n(A) = 2$.
### Nama hari
Satu hari dalam seminggu dipilih acak. Kejadian $B$: nama harinya diawali huruf S.
1. Harinya dari Senin sampai Minggu, jadi $n(S) = {}$ [[7]].
2. Yang diawali huruf S adalah Senin, Selasa, dan Sabtu.
3. Jadi $n(B) = {}$ [[3]].
### Giliranmu
Sebuah nomor diundi dari 15 sampai 40. Berapa $n(S)$?
jawab: 26
keliru: 25 | Nomor 15 juga ikut diundi.
bahas: Dari 15 sampai 40 ada $40 - 15 + 1 = 26$ nomor.
:::

## Jebakan umum | Jarang bukan berarti mustahil

:::jebakan
### Kemungkinannya kecil
salah: Hanya 1 pemenang dari 10.000 kupon, jadi menang itu mustahil
benar: Menang itu mungkin, hanya kecil kemungkinannya
Mustahil berarti tidak ada satu pun hasil yang cocok.
### Kejadian yang berisi banyak hasil
salah: Keluar mata 5, jadi kejadian "lebih dari 3" belum terjadi karena 4 dan 6 tidak keluar
benar: Keluar mata 5, jadi kejadian "lebih dari 3" terjadi
Satu hasil yang menjadi anggotanya sudah cukup.
:::

## Cek | Uji pemahamanmu

:::cek
Satu huruf dipilih dari kata KATAK. Himpunan semua huruf yang mungkin terpilih adalah …

- [ ] $\{K, T\}$
- [x] $\{K, A, T\}$
- [ ] $\{K, A, T, A, K\}$
- [ ] $\{A, K\}$

Petunjuk: Di dalam himpunan, anggota yang sama ditulis satu kali.
Pembahasan: Huruf yang mungkin terpilih hanya K, A, dan T. Huruf K dan A muncul dua kali di kata itu, tetapi di dalam himpunan cukup ditulis sekali.
:::

:::cek
Satu kartu diambil dari kartu bernomor 1 sampai 12. Kejadian yang anggotanya paling banyak adalah …

- [ ] kelipatan 5
- [ ] lebih dari 8
- [x] faktor dari 12
- [ ] kurang dari 6

Petunjuk: Daftarkan anggota setiap kejadian.
Pembahasan: Kelipatan 5 ada 2, lebih dari 8 ada 4, dan kurang dari 6 ada 5. Faktor dari 12 ada 6, yaitu 1, 2, 3, 4, 6, dan 12.
:::

:::cek
Paling sedikit berapa siswa harus berkumpul supaya pasti ada dua yang lahir pada nama hari yang sama?

- [ ] 7
- [x] 8
- [ ] 14
- [ ] 365

Petunjuk: Bayangkan tujuh kotak hari yang masing-masing sudah berisi satu siswa.
Pembahasan: Tujuh siswa masih mungkin lahir pada hari yang berbeda-beda. Siswa ke-8 pasti mengulang salah satunya.
:::
