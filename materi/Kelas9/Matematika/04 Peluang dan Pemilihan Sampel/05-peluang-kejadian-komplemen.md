---
judul: Kejadian Sebaliknya
soal: 6, 7
ringkas: Kupon yang memuat angka 7 mendapat hadiah. Berapa banyak yang tidak mendapat apa-apa?
pola: matematika
sampul: gambar/papan-kupon.webp
skrip: peluang
---
## Teka-teki | Kupon tanpa angka 7

![Papan berisi 100 kupon di perlombaan 17 Agustus](gambar/papan-kupon.webp)

Kupon bernomor 1 sampai 100 dibagikan. Yang nomornya memuat angka 7 mendapat hadiah.

:::tebak kupon
Berapa kupon yang tidak mendapat hadiah?
- 80
- * 81
- 90
terbukti: Yang memuat angka 7 ada 19: sepuluh yang satuannya 7, sepuluh dari 70 sampai 79, dan 77 dihitung sekali. Sisanya $100 - 19 = 81$.
meleset: Hitung dulu yang memuat angka 7: sepuluh yang satuannya 7, sepuluh dari 70 sampai 79, dan 77 dihitung sekali. Semuanya 19, jadi sisanya $100 - 19 = 81$.
:::

## Cari polanya | Tandai, lalu balik

:::alat kupon Papan seratus kupon
Segitiga biru menandai satu baris atau satu kolom sekaligus.
misi: tujuh | Tandai semua kupon yang memuat angka 7
misi: tanpa | Tandai semua kupon yang tidak memuat angka 7
misi: lima | Tandai semua kupon yang bukan kelipatan 5, paling banyak dengan 5 ketukan
:::

## Kenapa begitu | Setiap kupon masuk ke satu bagian

:::svg gambar/bar-komplemen.svg
Tidak ada kupon yang masuk ke dua bagian, dan tidak ada yang tersisa di luar.
:::

## Rumus dan syaratnya | Satu dikurangi peluangnya

:::rumus Peluang komplemen
$$P(A^c) = 1 - P(A)$$
$A^c$ dibaca "komplemen $A$", yaitu kejadian bahwa $A$ tidak terjadi. Ada juga yang menulisnya $A'$.
:::

Cara ini menghemat hitungan kalau sebaliknya lebih mudah didaftar, misalnya pada soal yang memuat kata "paling sedikit satu".

## Contoh bertahap | Koin, bus, dan telur

:::bertahap
### Paling sedikit satu gambar
Empat koin dilempar. Berapa peluang muncul paling sedikit satu gambar?
1. Semua hasilnya $2 \times 2 \times 2 \times 2 = 16$.
2. Sebaliknya "tidak ada gambar", yaitu hanya AAAA. Peluangnya $\frac{1}{16}$.
3. Jadi peluangnya $1 - \frac{1}{16} = \frac{15}{16}$.
### Bus terlambat
Peluang bus datang lebih awal 0,15 dan peluang datang tepat waktu 0,6. Berapa peluang bus terlambat?
1. Peluang tidak terlambat $0,15 + 0,6 = {}$ [[0,75]].
2. Peluang terlambat $1 - 0,75 = {}$ [[0,25]].
### Giliranmu
Dari 40 telur, 6 butir retak. Satu telur diambil acak. Berapa persen peluang terambil telur yang utuh?
jawab: 85
satuan: %
keliru: 15 | Itu peluang terambil telur yang retak.
keliru: 34 | Itu banyak telur yang utuh. Bagi dengan 40, lalu ubah ke persen.
bahas: Peluang retak $\frac{6}{40} = 0,15$. Peluang utuh $1 - 0,15 = 0,85$, yaitu 85%.
:::

## Jebakan umum | Menentukan sebaliknya

:::jebakan
### Paling sedikit satu
salah: Sebaliknya dari "paling sedikit satu gambar" adalah "semuanya gambar"
benar: Sebaliknya dari "paling sedikit satu gambar" adalah "tidak ada gambar"
"Semuanya gambar" justru termasuk kejadian yang ditanyakan.
### Batasnya terlewat
salah: Sebaliknya dari "lebih dari 4" adalah "kurang dari 4"
benar: Sebaliknya dari "lebih dari 4" adalah "4 atau kurang"
Angka 4 sendiri harus masuk ke salah satunya.
:::

## Cek | Uji pemahamanmu

:::cek
Dua dadu dilempar. Peluang jumlah matanya bukan 12 adalah …

- [ ] $\frac{1}{36}$
- [ ] $\frac{10}{11}$
- [ ] $\frac{11}{12}$
- [x] $\frac{35}{36}$

Petunjuk: Jumlah 12 hanya muncul dari satu pasangan.
Pembahasan: Jumlah 12 hanya dari $(6, 6)$, jadi peluangnya $\frac{1}{36}$. Peluang bukan 12 adalah $1 - \frac{1}{36} = \frac{35}{36}$.
:::

:::cek
Peluang sebuah kejadian tiga kali peluang komplemennya. Peluang kejadian itu adalah …

- [ ] $\frac{1}{4}$
- [ ] $\frac{1}{3}$
- [x] $\frac{3}{4}$
- [ ] $\frac{2}{3}$

Petunjuk: Jumlah keduanya 1. Bagi 1 menjadi 4 bagian yang sama.
Pembahasan: Komplemennya mendapat 1 bagian dan kejadiannya 3 bagian dari 4, jadi peluang kejadiannya $\frac{3}{4}$.
:::

:::cek
Satu bilangan dipilih acak dari 1 sampai 50. Peluang terpilih bilangan yang bukan bilangan kuadrat adalah …

- [ ] $\frac{7}{50}$
- [x] $\frac{43}{50}$
- [ ] $\frac{22}{25}$
- [ ] $\frac{21}{25}$

Petunjuk: Daftarkan bilangan kuadratnya, mulai dari 1.
Pembahasan: Bilangan kuadratnya 1, 4, 9, 16, 25, 36, dan 49, jadi ada 7. Peluang yang bukan kuadrat $1 - \frac{7}{50} = \frac{43}{50}$.
:::
