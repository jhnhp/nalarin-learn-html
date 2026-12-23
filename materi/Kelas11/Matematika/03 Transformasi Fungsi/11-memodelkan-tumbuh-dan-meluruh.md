---
judul: Memodelkan Tumbuh dan Meluruh
soal: 19, 20 | 19, 20 | 19, 20
ringkas: Obat di dalam darah, teh yang mendingin, dan bakteri yang membelah memakai rumus yang sama. Yang berbeda hanya bilangannya.
pola: matematika
sampul: gambar/obat.webp
skrip: transformasi
---

## Teka-teki | Sisa obat di dalam darah

![Botol obat, segelas air, beberapa tablet, dan jam weker di meja samping tempat tidur](gambar/obat.webp)

Seseorang minum obat 200 mg pada pukul 8. Misalkan jumlah obat di dalam tubuhnya tinggal separuh setiap 4 jam.

:::tebak obat
Berapa sisa obat itu setelah 8 jam?
- 0 mg
- * 50 mg
- 100 mg
- 150 mg
terbukti: Setelah 4 jam tersisa 100 mg. Setelah 8 jam tersisa separuhnya lagi, 50 mg.
meleset: Yang hilang selalu separuh dari sisanya: 200, lalu 100, lalu 50 mg.
:::

## Cari polanya | Atur tiga bilangannya

:::alat luruh Cocokkan dengan data
Semua datanya contoh. Mulai dari nilai di $t = 0$.
misi: obat | Cocokkan kurva dengan sisa obat
misi: teh | Cocokkan kurva dengan suhu teh yang mendingin
misi: bakteri | Cocokkan kurva dengan banyak bakteri
:::

## Kenapa begitu | Kurva dasar yang ditransformasi

Kurva obat berasal dari $y = \left(\frac12\right)^t$. Kurva itu diregangkan vertikal dengan faktor 200, dan horizontal dengan faktor 4. Kurva teh juga digeser ke atas, karena teh tidak bisa lebih dingin daripada ruangannya.

:::svg gambar/tiga-bagian.svg
Setelah setiap $T$, selisihnya dengan $k$ tinggal separuh.
:::

## Rumus dan syaratnya | Arti setiap bilangan

:::rumus Tumbuh dan meluruh
$$y = A \cdot c^{\frac{t}{T}} + k$$

Bagian eksponennya dikali $c$ setiap $T$ satuan waktu. Untuk yang berlipat dua, $c = 2$. Untuk yang tinggal separuh, $c = \frac12$.
:::

| Bilangan | Transformasinya | Artinya |
|---|---|---|
| $A$ | peregangan vertikal | selisih nilai awal dengan $k$ |
| $T$ | peregangan horizontal | waktu untuk sekali dikali $c$ |
| $k$ | pergeseran vertikal | asimtot; untuk yang meluruh, nilai yang akhirnya didekati |

Kalau kejadiannya baru mulai 5 jam kemudian, ganti $t$ dengan $t - 5$. Kurvanya bergeser 5 jam ke kanan.

## Contoh bertahap | Hitung berapa kali dikali

:::bertahap
### Teh yang mendingin
Teh bersuhu 80 °C berada di ruangan 30 °C. Selisih suhunya tinggal separuh setiap 15 menit. Berapa suhunya setelah 45 menit?
1. Suhu ruangan adalah asimtotnya, jadi $k = 30$ dan $A = 80 - 30 = 50$.
2. Dalam 45 menit, selisihnya tinggal separuh sebanyak $\frac{45}{15} = 3$ kali.
3. $y = 50 \times \left(\frac12\right)^3 + 30 = 36,25$ °C.
### Bakteri yang membelah
Ada 40 ribu bakteri, dan banyaknya berlipat dua setiap 3 jam. Berapa banyaknya setelah 9 jam?
1. Banyaknya berlipat dua sebanyak $\frac93 =$ [[3]] kali.
2. $2^3 =$ [[8]].
3. Jadi banyaknya [[320]] ribu.
### Sisa obat
Obat sebanyak 240 mg tinggal separuh setiap 6 jam. Berapa sisanya setelah 24 jam?
jawab: 15
satuan: mg
keliru: 60 | 24 jam berarti tinggal separuh sebanyak $\frac{24}{6}$ kali.
keliru: 30 | Itu sisa setelah 18 jam.
keliru: 0 | Separuh dari sisanya tidak pernah menjadi nol.
bahas: $240 \times \left(\frac12\right)^4 = \frac{240}{16} = 15$ mg.
:::

## Jebakan umum | Arti yang tertukar

:::jebakan
### Nilai awal dikira A
salah: Nilai awal $45 \cdot \left(\frac12\right)^{\frac{t}{20}} + 28$ adalah 45
benar: Nilai awal $45 \cdot \left(\frac12\right)^{\frac{t}{20}} + 28$ adalah 73
Di $t = 0$, bagian eksponennya 1. Jadi nilainya $45 + 28 = 73$.
### T dikira memampatkan
salah: $2^{\frac{t}{6}}$ tumbuh lebih cepat daripada $2^t$
benar: $2^{\frac{t}{6}}$ tumbuh lebih lambat daripada $2^t$
$2^{\frac{t}{6}}$ baru berlipat dua setelah 6 satuan waktu, karena grafiknya teregang horizontal dengan faktor 6.
:::

## Cek | Uji pemahamanmu

:::cek
Grafik $y = 500 \cdot 2^{\frac{t}{8}}$ didapat dari $y = 2^t$ dengan peregangan vertikal dengan faktor 500 dan …

- [ ] pemampatan horizontal dengan faktor $\frac18$
- [ ] pergeseran 8 satuan ke kanan
- [ ] pergeseran 8 satuan ke atas
- [x] peregangan horizontal dengan faktor 8

Petunjuk: Berapa lama sampai $2^{\frac{t}{8}}$ berlipat dua?
Pembahasan: $2^t$ berlipat dua setiap 1 satuan waktu, sedangkan $2^{\frac{t}{8}}$ setiap 8 satuan waktu. Jadi grafiknya 8 kali lebih lebar.
:::

:::cek
Suhu semangkuk sup setelah $t$ menit adalah $y = 56 \cdot \left(\frac12\right)^{\frac{t}{12}} + 26$ derajat Celsius. Lama-lama suhunya mendekati …

- [ ] 0 °C
- [x] 26 °C
- [ ] 56 °C
- [ ] 82 °C

Petunjuk: Bagian eksponennya makin lama makin kecil.
Pembahasan: Bagian eksponennya mendekati 0, jadi suhunya mendekati 26 °C, yaitu suhu ruangan. Suhu awalnya 82 °C.
:::

:::cek
Sebanyak 96 gram zat radioaktif tinggal separuh setiap 8 hari. Sisanya setelah 32 hari adalah …

- [x] 6 gram
- [ ] 12 gram
- [ ] 24 gram
- [ ] 3 gram

Petunjuk: Hitung dulu berapa kali zat itu tinggal separuh.
Pembahasan: $\frac{32}{8} = 4$ kali, jadi sisanya $96 \times \left(\frac12\right)^4 = 6$ gram.
:::
