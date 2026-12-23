---
judul: Kovarians
soal: | 5, 8 | 8
ringkas: Mata bisa melihat titik-titiknya naik. Kovarians menyatakan arah itu dengan satu angka.
pola: matematika
sampul: gambar/kecambah-lampu.webp
skrip: bivariat
---

## Teka-teki | Kecambah yang mencari cahaya

![Lima pot kecambah berjajar menjauhi lampu, yang lebih jauh cenderung lebih tinggi](gambar/kecambah-lampu.webp)

Kecambah yang kurang cahaya tumbuh lebih panjang. Lima pot ini diletakkan 1 sampai 5 desimeter dari lampu. Tingginya 2, 4, 3, 6, dan 5 cm (contoh).

:::tanya
Titik-titiknya naik, tetapi tidak lurus. Bisakah arahnya dinyatakan dengan satu angka?
:::

## Cari polanya | Kotak dari titik rata-rata

Setiap titik membentuk persegi panjang dengan titik rata-ratanya. Kotak biru bernilai positif, kotak jingga bernilai negatif.

:::alat kuadran Geser kecambahnya naik atau turun
misi: negatif | Buat kovariansnya negatif
misi: nol | Buat kovariansnya nol, tetapi tinggi kecambahnya tetap berbeda-beda
misi: satuan | Ganti satuannya, lalu lihat apa yang berubah
:::

## Kenapa begitu | Tanda hasil kalinya

Garis rata-rata membagi bidang menjadi empat daerah. Di setiap daerah, kalikan simpangan $x$ dengan simpangan $y$.

:::svg gambar/empat-daerah.svg
Tanda yang sama menghasilkan positif. Tanda yang berbeda menghasilkan negatif.
:::

Kalau titiknya lebih banyak di kanan atas dan kiri bawah, jumlahnya positif, jadi arahnya naik.

## Rumus dan syaratnya | Rata-rata hasil kali simpangan

:::rumus Kovarians
$$\text{Cov}(X, Y) = \frac{\sum (x - \bar{x})(y - \bar{y})}{n}$$
$\bar{x}$ dan $\bar{y}$ adalah rata-ratanya, dan $n$ banyak pasangan datanya.
:::

| Kovarians | Arah hubungannya |
|---|---|
| Positif | $y$ cenderung naik saat $x$ naik |
| Negatif | $y$ cenderung turun saat $x$ naik |
| Nol | Tidak ada arah linear |

:::info Pembagi yang lain
Sebagian program komputer membagi dengan $n - 1$ kalau datanya hanya sampel. Di bab ini dan kuisnya, pembaginya $n$.
:::

## Contoh bertahap | Rata-rata, simpangan, lalu kalikan

:::bertahap
### Kecambah di atas
Jaraknya 1, 2, 3, 4, 5 dm dan tingginya 2, 4, 3, 6, 5 cm. Berapa kovariansnya?
1. Rata-ratanya $\bar{x} = 3$ dan $\bar{y} = 4$.
2. Hasil kali simpangannya: $(-2)(-2) = 4$, lalu $(-1)(0) = 0$, $(0)(-1) = 0$, $(1)(2) = 2$, dan $(2)(1) = 2$.
3. Jumlahnya 8, lalu dibagi 5: $\text{Cov} = \frac{8}{5} = 1,6$. Arahnya positif.
### Kain yang dijemur
Setelah dijemur 0, 1, 2, 3, 4 jam, berat sehelai kain basah 9, 7, 6, 4, 4 ons (contoh).
1. Rata-ratanya $\bar{x} = 2$ dan $\bar{y} =$ [[6]].
2. Hasil kali simpangannya $-6$, $-1$, $0$, $-2$, dan [[-4]].
3. Jumlahnya $-13$, jadi $\text{Cov} = \frac{-13}{5} =$ [[-2,6]].
### Empat melon
Umur empat buah melon 2, 4, 6, 8 minggu dan beratnya 5, 9, 7, 11 ons (contoh). Berapa kovariansnya?
jawab: 4
keliru: 16 | 16 baru jumlah hasil kalinya. Bagi dengan banyak melonnya.
keliru: 44 | Kurangi dulu setiap data dengan rata-ratanya, baru dikalikan.
bahas: $\bar{x} = 5$ dan $\bar{y} = 8$. Hasil kali simpangannya $9$, $-1$, $-1$, dan $9$. Jumlahnya 16, jadi $\text{Cov} = \frac{16}{4} = 4$.
:::

## Jebakan umum | Besarnya jangan dibandingkan

:::jebakan
### Kovarians besar dikira kuat
salah: Kovarians 50 lebih kuat daripada kovarians 5
benar: Besarnya bergantung pada satuannya. Yang bisa dibaca hanya tandanya
### Lupa mengurangi rata-rata
salah: $\text{Cov} = \frac{\sum xy}{n}$
benar: $\text{Cov} = \frac{\sum xy}{n} - \bar{x}\bar{y}$
:::

## Cek | Uji pemahamanmu

:::cek
Sebagian besar titik berada di kiri atas dan kanan bawah titik rata-rata. Kovariansnya …

- [ ] positif
- [x] negatif
- [ ] nol
- [ ] lebih dari 1

Petunjuk: Di kiri atas, $x$ di bawah rata-rata dan $y$ di atas rata-rata.
Pembahasan: Di kedua daerah itu tanda simpangannya berlawanan, jadi hasil kalinya negatif.
:::

:::cek
Kovarians panjang dan lebar daun adalah 12 kalau lebarnya dalam sentimeter. Kalau lebarnya ditulis dalam milimeter, kovariansnya menjadi …

- [ ] 1,2
- [ ] 12
- [ ] 22
- [x] 120

Petunjuk: Semua simpangan lebarnya menjadi sepuluh kali lipat.
Pembahasan: $12 \times 10 = 120$. Daunnya sama, tetapi angkanya berubah karena satuannya berubah.
:::

:::cek
Suhu lemari es dicatat pada jam 1, 2, 3, 4, dan 5. Hasilnya selalu 4 °C. Kovarians jam dan suhunya …

- [x] 0
- [ ] 3
- [ ] 4
- [ ] 12

Petunjuk: Berapa simpangan suhu dari rata-ratanya?
Pembahasan: Semua suhunya sama dengan rata-rata, jadi simpangannya 0. Hasil kalinya juga 0.
:::
