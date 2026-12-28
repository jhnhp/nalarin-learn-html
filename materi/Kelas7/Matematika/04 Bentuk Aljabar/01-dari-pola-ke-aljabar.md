---
judul: Dari Pola ke Huruf
soal: 7
ringkas: Satu segitiga butuh tiga stik. Berapa stik untuk sembilan segitiga yang saling menempel?
pola: matematika
sampul: gambar/jembatan-stik.webp
skrip: pola
---
## Teka-teki | Berapa stik untuk rangka ini?

![Rangka jembatan dari stik es krim di atas alas potong hijau: sembilan segitiga yang saling menempel](gambar/jembatan-stik.webp)

Satu segitiga dibuat dari 3 stik. Rangka jembatan ini terdiri dari 9 segitiga berderet.

:::tebak stik
Berapa stik yang dipakai?
- 27 stik
- 21 stik
- * 19 stik
terbukti: Segitiga pertama memakai 3 stik. Delapan segitiga berikutnya masing-masing hanya menambah 2, karena satu sisinya sudah ada. $3 + 8 \times 2 = 19$.
meleset: Dua segitiga yang menempel memakai satu stik bersama. Segitiga pertama memakai 3 stik, lalu delapan berikutnya masing-masing menambah 2: $3 + 8 \times 2 = 19$.
:::

## Cari polanya | Bangun rangkanya, lalu cari aturannya

:::alat stik Rangka dari stik
Geser $n$ untuk mengisi tabel. Lalu atur kedua angka sampai aturanmu cocok di setiap kolom.
misi: sembilan | Bangun rangka 9 segitiga dan cocokkan dengan tebakanmu
misi: aturan | Temukan aturan banyak stik untuk segitiga
misi: rumah | Temukan aturan untuk deretan rumah
:::

## Kenapa begitu | Satu stik di awal, lalu dua setiap kali

:::svg gambar/pola-stik.svg
Stik jingga hanya dipasang sekali. Setiap segitiga menambah dua stik biru.
:::

Huruf $n$ berarti "berapa pun banyak segitiganya". Untuk 9 atau 900 segitiga, aturannya tetap satu.

## Rumus dan syaratnya | Huruf mewakili bilangan

:::definisi Variabel dan bentuk aljabar
Variabel adalah huruf yang mewakili bilangan, misalnya $n$ atau $x$. Bentuk aljabar adalah gabungan bilangan, variabel, dan operasi hitung, misalnya $2n + 1$.

Tanda kalinya tidak ditulis: $2 \times n$ menjadi $2n$, dan $1 \times n$ cukup $n$.
:::

:::rumus Pola yang bertambah tetap
$$\text{pola ke-}n = b \times n + s$$

$b$ adalah tambahan di setiap langkah. $s$ adalah sisanya, yaitu pola pertama dikurangi $b$.
:::

## Contoh bertahap | Cari tambahannya, lalu sisanya

:::bertahap
### Dari barisan ke aturan
Pola 5, 8, 11, 14, … Berapa bilangan ke-30?
1. Setiap langkah bertambah 3, jadi ada $3n$.
2. Sisanya $5 - 3 = 2$, jadi aturannya $3n + 2$.
3. $3 \times 30 + 2 = 92$
### Tumpukan kursi
Satu kursi plastik tingginya 80 cm. Setiap kursi yang ditumpuk di atasnya menambah 5 cm. Berapa tinggi tumpukan 12 kursi?
1. Tambahannya 5 dan sisanya $80 - 5 =$ [[75]].
2. Aturannya $5n + 75$.
3. Untuk 12 kursi, tingginya $5 \times 12 + 75 =$ [[135]] cm.
### Giliranmu
Pola 7, 13, 19, 25, … Berapa bilangan ke-20?
jawab: 121
keliru: 120 | Tambahannya memang 6. Sekarang cari sisanya dari pola pertama.
keliru: 127 | Dari pola ke-1 sampai ke-20 hanya ada 19 langkah.
bahas: Tambahannya 6 dan sisanya $7 - 6 = 1$, jadi aturannya $6n + 1$. Untuk $n = 20$: $6 \times 20 + 1 = 121$.
:::

:::cerita
### Sekitar tahun 820 · Bagdad
gambar: gambar/cerita-bagdad.webp Ilustrasi al-Khwarizmi menulis buku di meja rendah di Bagdad
Dari judul buku al-Khwarizmi lahir kata aljabar. Isinya belum memakai lambang: "kuadrat dan sepuluh akar sama dengan 39".
### Tahun 1591 · Tours, Prancis
gambar: gambar/cerita-tours.webp Ilustrasi selembar kertas dengan huruf A dan E di atas garis, serta B dan D di bawahnya
Viète mulai memakai huruf. Huruf vokal untuk bilangan yang dicari, konsonan untuk yang sudah diketahui.
### Tahun 1637 · Leiden, Belanda
gambar: gambar/cerita-leiden.webp Ilustrasi mesin cetak kayu dan huruf logam x, y, z
Descartes memilih $x$, $y$, dan $z$ untuk yang dicari. Kalimat dari Bagdad tadi sekarang ditulis $x^2 + 10x = 39$.
### Sumber
Sumber: MacTutor tentang [al-Khwarizmi](https://mathshistory.st-andrews.ac.uk/Biographies/Al-Khwarizmi/), [Viète](https://mathshistory.st-andrews.ac.uk/Biographies/Viete/), dan [huruf variabel](https://mathshistory.st-andrews.ac.uk/Miller/mathsym/variables/), serta [Wikipedia](https://en.wikipedia.org/wiki/Al-Jabr). Descartes tidak menjelaskan alasannya memilih huruf itu.
:::

## Jebakan umum | Tambahan menjadi pengali

:::jebakan
### Tambahan ditulis sebagai angka lepas
salah: Pola 6, 10, 14, 18 bertambah 4, jadi aturannya $n + 4$
benar: Pola 6, 10, 14, 18 bertambah 4, jadi aturannya $4n + 2$
Cek dengan pola kedua: $4 \times 2 + 2 = 10$, sedangkan $2 + 4 = 6$.
### Angka dan huruf dijejerkan
salah: Untuk $n = 5$, $2n$ menjadi 25
benar: Untuk $n = 5$, $2n$ menjadi $2 \times 5 = 10$
Angka yang menempel pada huruf berarti dikali.
:::

## Cek | Uji pemahamanmu

:::cek
Aturan untuk pola 8, 15, 22, 29, … adalah …

- [ ] $n + 7$
- [ ] $8n + 7$
- [x] $7n + 1$
- [ ] $7n + 8$

Petunjuk: Cari dulu tambahan di setiap langkah.
Pembahasan: Tambahannya 7 dan sisanya $8 - 7 = 1$, jadi $7n + 1$. Cek pola kedua: $7 \times 2 + 1 = 15$.
:::

:::cek
Satu gelas plastik tingginya 12 cm. Setiap gelas yang ditumpuk menambah 2 cm. Tinggi tumpukan $n$ gelas, dalam cm, adalah …

- [x] $2n + 10$
- [ ] $2n + 12$
- [ ] $12n + 2$
- [ ] $14n$

Petunjuk: Untuk $n = 1$, tingginya harus 12 cm.
Pembahasan: Tambahannya 2 dan sisanya $12 - 2 = 10$, jadi $2n + 10$. Untuk satu gelas: $2 \times 1 + 10 = 12$ cm.
:::

:::cek
Deretan $n$ rumah memakai $4n + 1$ stik. Angka 1 di aturan itu adalah …

- [ ] rumah yang pertama
- [ ] tambahan stik untuk setiap rumah
- [ ] stik untuk atapnya
- [x] dinding paling kiri, yang dipasang sekali saja

Petunjuk: Stik mana yang tidak ikut bertambah ketika rumahnya bertambah?
Pembahasan: Setiap rumah menambah 4 stik: dua atap, satu lantai, dan satu dinding kanan. Dinding paling kiri hanya dipasang sekali.
:::
