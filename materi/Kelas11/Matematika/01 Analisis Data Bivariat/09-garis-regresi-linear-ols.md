---
judul: Garis Best-Fit
soal: 11, 12, 15 | 10, 11, 15 | 10, 16
ringkas: Banyak garis bisa lewat di antara titik-titik. Hanya satu yang paling dekat dengan semuanya, dan persamaannya bisa dihitung.
pola: matematika
sampul: gambar/papan-benang.webp
skrip: bivariat
---

## Teka-teki | Satu benang untuk lima pin

![Papan gabus dengan lima pin biru dan seutas benang merah yang ditarik lurus di antaranya](gambar/papan-benang.webp)

Lima pin biru mewakili lima pemain basket: lama latihannya setiap minggu, dan lemparan yang masuk dari 10 kali mencoba. Datanya contoh.

:::tanya
Di mana benang lurusnya ditarik supaya paling dekat dengan semua pin?
:::

## Cari polanya | Kecilkan luas perseginya

Jarak tegak setiap titik ke garis menjadi sisi sebuah persegi.

:::alat garis Tarik garis terbaikmu
misi: nol | Lewatkan garis mendatar melalui titik rata-rata, lalu lihat jumlah jaraknya
misi: kecil | Buat jumlah luas perseginya sekecil mungkin
:::

## Kenapa begitu | Jaraknya dikuadratkan

Jarak di atas garis dihitung positif, di bawahnya negatif. Kalau hanya dijumlahkan, keduanya saling menghapus, jadi garis yang buruk pun bisa berjumlah nol. Karena itu jaraknya dikuadratkan dulu.

Garis dengan jumlah kuadrat terkecil disebut **garis best-fit** atau garis regresi. Garis ini selalu melewati titik rata-rata $(\bar{x}, \bar{y})$.

:::cerita
### Sekitar 1875 · Biji besar, keturunan sedang
gambar: gambar/galton-ercis.webp Tujuh kelompok biji ercis di atas meja, dari yang paling kecil sampai yang paling besar
Francis Galton menanam biji ercis dalam tujuh ukuran. Keturunan biji besar ternyata lebih kecil daripada induknya, dan keturunan biji kecil lebih besar. Ukurannya kembali mendekati rata-rata.
### 1886 · Orang tua dan anak
gambar: gambar/galton-tinggi.webp Tiang kayu pengukur tinggi badan dengan garis-garis tanda
Pola itu muncul lagi pada tinggi lebih dari 900 anak dewasa. Selisihnya dari rata-rata hanya sekitar dua pertiga selisih orang tuanya. Galton menyebutnya *regression*, artinya kembali. Dari situlah nama garis regresi.
### 1888 · Satu angka untuk hubungannya
gambar: gambar/galton-jangka.webp Jangka pengukur dari kuningan di atas buku catatan berisi kolom angka
Galton membuat indeks korelasi dari ukuran dua bagian tubuh orang yang sama. Karl Pearson lalu mengembangkannya menjadi koefisien $r$.
### Sumber
Sumber: MacTutor, Universitas St Andrews, tentang [Galton](https://mathshistory.st-andrews.ac.uk/Biographies/Galton/) dan [Pearson](https://mathshistory.st-andrews.ac.uk/Biographies/Pearson/), serta [Universitas York](https://www.york.ac.uk/depts/maths/histstat/galton_reg.htm).
:::

## Rumus dan syaratnya | Kemiringan dulu, lalu konstanta

:::rumus Persamaan garis best-fit
$$\hat{y} = a + bx$$
$$b = \frac{SS_{xy}}{SS_{xx}}$$
$$a = \bar{y} - b\bar{x}$$
$\hat{y}$ (dibaca "y topi") adalah nilai perkiraan.
:::

- $b$ adalah kemiringan: perubahan $\hat{y}$ setiap $x$ bertambah 1.
- $a$ adalah nilai $\hat{y}$ saat $x = 0$.

Kalau yang diketahui hanya jumlah-jumlahnya, kemiringannya:

$$b = \frac{n\sum xy - \sum x \sum y}{n\sum x^2 - (\sum x)^2}$$

## Contoh bertahap | Dari lima titik ke satu garis

:::bertahap
### Lima pemain basket
Lama latihannya 1, 2, 3, 4, 5 jam. Lemparan yang masuk 2, 5, 4, 7, 7. Tentukan garis best-fit-nya.
1. $\bar{x} = 3$ dan $\bar{y} = 5$. Dari simpangannya, $SS_{xy} = 6 + 0 + 0 + 2 + 4 = 12$ dan $SS_{xx} = 10$.
2. Kemiringannya $b = \frac{12}{10} = 1,2$. Konstantanya $a = 5 - 1,2 \times 3 = 1,4$.
3. Jadi $\hat{y} = 1,4 + 1,2x$. Setiap tambahan 1 jam latihan, perkiraannya naik 1,2 lemparan.
### Kain yang dijemur
Dari pelajaran sebelumnya, $SS_{xy} = -13$, $SS_{xx} = 10$, $\bar{x} = 2$ jam, dan $\bar{y} = 6$ ons.
1. Kemiringannya $b = \frac{-13}{10} =$ [[-1,3]].
2. Konstantanya $a = 6 - (-1,3) \times 2 =$ [[8,6]].
3. Artinya, setiap jam berat kainnya berkurang sekitar [[1,3]] ons.
### Dari titik rata-rata
Sebuah garis best-fit punya kemiringan $b = 3,5$. Titik rata-ratanya $(8, 50)$. Berapa $a$?
jawab: 22
keliru: 78 | $b\bar{x}$ dikurangkan dari $\bar{y}$, bukan ditambahkan.
keliru: -167 | $\bar{x}$ dan $\bar{y}$ tertukar. Yang pertama selalu $\bar{x}$.
bahas: Garisnya melewati $(8, 50)$, jadi $a = 50 - 3,5 \times 8 = 22$.
:::

## Jebakan umum | Tertukar dan terlewat

:::jebakan
### Kemiringan dikira koefisien korelasi
salah: $b = 1,2$, jadi $r = 1,2$
benar: $b$ punya satuan dan bisa berapa saja. $r$ selalu di antara $-1$ dan $1$
Tandanya memang selalu sama: kalau $b$ negatif, $r$ juga negatif.
### Dipaksa melewati titik data
salah: Garis best-fit harus melewati sebanyak mungkin titik
benar: Yang pasti dilewati hanya $(\bar{x}, \bar{y})$
:::

## Cek | Uji pemahamanmu

:::cek
Garis best-fit harga sewa sepeda (ribu rupiah) terhadap lama sewa (jam) adalah $\hat{y} = 6 + 4x$. Arti angka 4 adalah …

- [x] setiap tambahan 1 jam, perkiraan harganya naik 4 ribu rupiah
- [ ] harga sewa paling murah 4 ribu rupiah
- [ ] sepeda disewa paling lama 4 jam
- [ ] koefisien korelasinya 4

Petunjuk: Angka 4 dikalikan dengan lama sewa.
Pembahasan: $b = 4$ adalah perubahan $\hat{y}$ setiap $x$ bertambah 1 jam. Angka 6 adalah perkiraan harga saat $x = 0$.
:::

:::cek
Data $(2, 7)$, $(4, 6)$, $(6, 2)$ punya $\bar{x} = 4$ dan $\bar{y} = 5$. Kemiringan garis best-fit-nya …

- [ ] $-2,5$
- [ ] $-10$
- [x] $-1,25$
- [ ] $1,25$

Petunjuk: Hitung $SS_{xy}$ dan $SS_{xx}$ dari simpangannya.
Pembahasan: $SS_{xy} = -4 + 0 - 6 = -10$ dan $SS_{xx} = 4 + 0 + 4 = 8$. Jadi $b = \frac{-10}{8} = -1,25$.
:::

:::cek
Rata-rata lama tidur 8 jam dan rata-rata skor permainan 60. Titik yang pasti dilewati garis best-fit skor terhadap lama tidur adalah …

- [ ] $(0, 0)$
- [ ] $(60, 8)$
- [ ] $(0, 60)$
- [x] $(8, 60)$

Petunjuk: Lama tidur di sumbu $x$, skor di sumbu $y$.
Pembahasan: Garis best-fit selalu melewati $(\bar{x}, \bar{y}) = (8, 60)$.
:::
