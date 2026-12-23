---
mapel: Matematika Tingkat Lanjut
kelas: TKA SMA
bab: 1 Matriks
judul: Determinan sebagai faktor luas
ringkas: Determinan bukan sekadar hitungan silang. Angka itu memberi tahu berapa kali luas sebuah gambar berubah setelah ditarik dan dimiringkan.
pola: matematika
sampul: aset/gambar/lain-matriks.webp
menonjol: Dua panah yang bisa diseret memperlihatkan arti determinan: membesar, terbalik, atau gepeng.
skrip: determinan
---
## Teka-teki | Berapa luas ubin yang sudah ditarik miring?

![Ubin biru satu petak ditarik menjadi jajargenjang jingga di atas lantai berpetak](aset/gambar/lain-matriks.webp "Ubin biru luasnya 1 petak. Sudut kanannya ditarik ke (3, 1), sudut atasnya ke (1, 2).")

Di aplikasi pengolah gambar, kamu bisa menarik sudut sebuah foto sampai miring. Di gambar ini, ubin biru seluas 1 petak ditarik menjadi jajargenjang jingga.

:::tebak luas
Tanpa menghitung, berapa kira-kira luas jajargenjang jingga itu?
- 3 petak, karena panah merahnya sampai ke angka 3
- * 5 petak
- 6 petak, karena 3 dikali 2
- 7 petak, karena semua angkanya dijumlahkan
terbukti: Luasnya 5 petak. Bagian berikutnya memperlihatkan dari mana angka 5 itu datang.
meleset: Luasnya 5 petak. Kemiringannya ikut mengurangi luas, dan bagian berikutnya memperlihatkan seberapa banyak.
:::

## Cari polanya | Seret panahnya, perhatikan luasnya

Tarikan itu bisa ditulis sebagai matriks. Kolom pertamanya ujung panah merah, kolom keduanya ujung panah hijau.

$$M = \begin{pmatrix} a & b \\ c & d \end{pmatrix}, \quad \text{merah } (a, c), \quad \text{hijau } (b, d)$$

:::alat ubin Tarik ubinnya
Seret bulatan di ujung panah. Dengan papan ketik, pilih bulatannya lalu tekan tombol panah. Catat tiga atau empat bentuk, lalu cari hubungan antara tiga angka di tiap baris.
:::

:::tanya
Bagaimana luasnya didapat dari $a \times d$ dan $b \times c$?
:::

## Kenapa begitu | Luas besar dikurangi yang bukan jajargenjang

Kurung jajargenjangnya dengan persegi panjang selebar $a + b$ dan setinggi $c + d$. Bagian yang tersisa mudah dihitung.

:::svg aset/gambar/mtl-bukti.svg
Sisanya dua persegi panjang kecil dan dua pasang segitiga yang sama. Di gambar ini semua angkanya positif dan panah hijau ada di atas panah merah. Kedudukan lain memberi rumus yang sama, hanya tandanya yang bisa berubah.
:::

:::contoh Kurangi satu per satu
Berapa luas jajargenjangnya, ditulis dengan $a$, $b$, $c$, dan $d$?
1. Luas persegi panjang besar: $(a+b)(c+d) = ac + ad + bc + bd$
2. Dua persegi panjang kecil luasnya $2bc$. Dua segitiga di bawah dan di atas luasnya $ac$, dua segitiga di kiri dan kanan luasnya $bd$.
3. Kurangkan semuanya: $ac + ad + bc + bd - 2bc - ac - bd = ad - bc$
Jawaban: Luasnya $ad - bc$. Untuk ubin tadi, $3 \times 2 - 1 \times 1 = 5$ petak.
:::

## Rumus dan syaratnya | Satu angka, tiga kabar

:::rumus Determinan matriks 2 × 2
$$\det M = ad - bc$$
$$\text{luas akhir} = |\det M| \times \text{luas awal}$$
- $a$, $d$: angka pada diagonal dari kiri atas ke kanan bawah
- $b$, $c$: dua angka lainnya
:::

Faktor ini berlaku untuk bentuk apa pun, karena setiap bentuk bisa dibayangkan tersusun dari petak-petak yang sangat kecil.

| Determinan | Yang terjadi pada gambar |
|---|---|
| Positif | Luasnya dikalikan, arahnya tidak terbalik |
| Negatif | Luasnya dikalikan, gambarnya terbalik seperti di cermin |
| Nol | Gambarnya gepeng menjadi garis atau titik, luasnya hilang |

:::tips Kenapa determinan nol berarti tidak punya invers
Invers bertugas mengembalikan gambar ke bentuk semula. Kalau gambarnya sudah gepeng menjadi garis, banyak titik menumpuk di tempat yang sama dan tidak ada cara untuk memisahkannya lagi.
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Segitiga yang ditransformasi
Sebuah segitiga luasnya 6 satuan luas. Setiap titiknya dipetakan oleh matriks $\begin{pmatrix} 3 & 1 \\ 2 & 4 \end{pmatrix}$. Berapa luas bayangannya?
1. Yang ditanyakan hanya luas, jadi titik-titiknya tidak perlu dihitung satu per satu.
2. $\det M = 3 \times 4 - 1 \times 2 = 10$
3. Luas bayangannya $10 \times 6 = 60$ satuan luas.
### Luas segitiga dari koordinat
Segitiga bersudut di $(0, 0)$, $(5, 1)$, dan $(2, 4)$. Berapa luasnya?
1. Jadikan dua sisi yang keluar dari $(0, 0)$ sebagai kolom matriks: $\begin{pmatrix} 5 & 2 \\ 1 & 4 \end{pmatrix}$
2. Hasil kali diagonalnya, $5 \times 4 =$ [[20]]
3. Hasil kali dua angka lainnya, $2 \times 1 =$ [[2]]
4. Luas jajargenjangnya [[18]] satuan luas.
5. Segitiga adalah setengah jajargenjang, jadi luasnya [[9]] satuan luas.
### Matriks yang membuat gambar gepeng
Matriks $\begin{pmatrix} k & 3 \\ 4 & 6 \end{pmatrix}$ mengubah semua gambar menjadi garis. Berapa nilai $k$?
jawab: 2
keliru: -2 | Periksa tandanya. Determinannya $6k - 12$, bukan $6k + 12$.
keliru: 8 | Kamu mengalikan pasangan yang salah. $k$ berpasangan dengan 6, sedangkan 3 berpasangan dengan 4.
keliru: 12 | Itu hasil $3 \times 4$. Masih perlu dibagi 6.
bahas: Gambarnya gepeng, jadi $\det = 0$. Dari $6k - 12 = 0$ didapat $k = 2$. Kedua kolomnya, $(2, 4)$ dan $(3, 6)$, memang segaris.
:::

## Jebakan umum | Tiga kesalahan yang paling sering

:::jebakan
### Mengalikan pasangan yang salah
salah: $\det M = ab - cd$
benar: $\det M = ad - bc$
Yang dikalikan adalah angka yang bersilangan, bukan yang sebaris.
### Luas yang negatif
salah: Determinannya $-7$, jadi luasnya $-7$ kali
benar: Luasnya 7 kali, dan gambarnya terbalik
Luas tidak pernah negatif. Tanda minus hanya bercerita tentang arah.
### Determinan nol bukan matriks nol
salah: $\det M = 0$ berarti semua elemennya 0
benar: $\det M = 0$ berarti kedua kolomnya segaris
Di alat tadi, pilih "Gepeng". Keempat angkanya bukan nol, tetapi luasnya habis.
:::

## Cek | Uji pemahamanmu

:::cek
Foto seluas 12 cm² diubah dengan matriks $\begin{pmatrix} 2 & 5 \\ 1 & 3 \end{pmatrix}$. Apa yang terjadi pada luasnya?
- [x] Tetap 12 cm², walaupun bentuknya berubah
- [ ] Menjadi 72 cm²
- [ ] Menjadi 132 cm²
- [ ] Menjadi 0 karena fotonya gepeng
Petunjuk: Hitung $ad - bc$ dulu.
Pembahasan: $\det = 2 \times 3 - 5 \times 1 = 1$. Fotonya miring dan memanjang, tetapi luasnya tetap.
:::

:::cek
Matriks mana yang membuat semua gambar menjadi gepeng?
- [ ] $\begin{pmatrix} 2 & 1 \\ 6 & -3 \end{pmatrix}$
- [x] $\begin{pmatrix} 2 & -1 \\ -6 & 3 \end{pmatrix}$
- [ ] $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$
- [ ] $\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$
Petunjuk: Gepeng berarti kedua kolomnya segaris.
Pembahasan: $2 \times 3 - (-1) \times (-6) = 6 - 6 = 0$. Kolom pertamanya $-2$ kali kolom kedua, jadi keduanya segaris.
:::

:::cek
Segitiga bersudut di $(1, 1)$, $(4, 2)$, dan $(2, 5)$. Berapa luasnya?
- [ ] 4,5 satuan luas
- [x] 5,5 satuan luas
- [ ] 9 satuan luas
- [ ] 11 satuan luas
Petunjuk: Geser dulu supaya satu sudutnya di $(0, 0)$. Kurangi setiap titik dengan $(1, 1)$.
Pembahasan: Sisinya menjadi $(3, 1)$ dan $(1, 4)$. Determinannya $3 \times 4 - 1 \times 1 = 11$, dan luas segitiganya setengahnya, 5,5.
:::
