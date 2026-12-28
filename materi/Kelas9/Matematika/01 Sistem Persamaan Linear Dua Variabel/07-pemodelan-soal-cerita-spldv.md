---
judul: Dari Cerita ke Dua Persamaan
soal: 9, 10, 14, 17, 18, 19, 20
ringkas: Lima belas perahu harus terisi penuh oleh 74 orang. Bagian tersulitnya bukan menghitung, tetapi menulis persamaannya.
pola: matematika
sampul: gambar/perahu.webp
skrip: spldv
---
## Teka-teki | Berapa perahu yang besar?

![Perahu-perahu kayu kecil dan besar bersandar di danau yang tenang](gambar/perahu.webp "Ilustrasi. Perahu kecil dan perahu besar di tepi danau.")

Rombongan 74 orang menyeberangi danau dengan 15 perahu. Perahu kecil muat 4 orang, perahu besar muat 6 orang. Semua perahu terisi penuh.

:::alat perahu Tukar perahunya
Mulai dari semua perahu kecil, lalu tukar satu per satu.
misi: kecil | Hitung tempat duduk kalau semuanya perahu kecil
misi: pas | Buat tempat duduknya pas 74
:::

:::tanya
Bagaimana menemukan jawabannya tanpa mencoba satu per satu?
:::

## Cari polanya | Dua kalimat, dua persamaan

Ada dua hal yang belum diketahui. Beri nama: $k$ banyak perahu kecil, $b$ banyak perahu besar. Lalu cari dua kalimat yang memuat bilangan.

| Yang dihitung | Kecil | Besar | Jumlah |
|---|:--:|:--:|:--:|
| Perahu | $k$ | $b$ | 15 |
| Orang | $4k$ | $6b$ | 74 |

Setiap baris menjadi satu persamaan: $k + b = 15$ dan $4k + 6b = 74$.

## Kenapa begitu | Alatnya juga melakukan eliminasi

Semua perahu kecil berarti $4k + 4b = 60$. Kurangkan dari persamaan kedua:

$$2b = 14$$

Itulah 14 kursi yang kurang tadi. Setiap penukaran menutup 2 kursi, jadi $b = 7$ dan $k = 8$.

## Rumus dan syaratnya | Empat langkah

:::alur Membaca soal cerita
**Beri nama** dua hal yang belum diketahui, lengkap dengan satuannya
**Tulis** dua persamaan dari dua informasi
**Hitung** dengan cara yang paling pendek
**Jawab** yang ditanyakan, lalu cocokkan dengan ceritanya
:::

Langkah terakhir sering terlewat. Yang ditanyakan bisa jumlahnya, selisihnya, atau belanja lain, bukan $x$ atau $y$ saja.

## Contoh bertahap | Harga, jumlah, dan belanja baru

:::bertahap
### Dua belanja di toko yang sama
Empat pensil warna dan 1 penghapus seharga Rp17.000. Dua pensil warna dan 3 penghapus seharga Rp16.000. Berapa harga 5 pensil warna dan 5 penghapus?
1. Misalkan $w$ harga sebuah pensil warna dan $h$ harga sebuah penghapus, dalam ribuan rupiah.
2. Persamaannya $4w + h = 17$ dan $2w + 3h = 16$.
3. Kalikan yang kedua dengan 2: $4w + 6h = 32$. Kurangkan dengan yang pertama: $5h = 15$, jadi $h = 3$.
4. Masukkan ke $4w + h = 17$: $4w = 14$, jadi $w = 3,5$.
5. Yang ditanyakan $5w + 5h = 5 \times 3,5 + 5 \times 3 = 32,5$, yaitu Rp32.500.
### Banyak barang dan uangnya
Sebuah kantin menjual 50 porsi, yaitu soto Rp12.000 dan nasi goreng Rp15.000. Uang yang terkumpul Rp660.000. Berapa porsi nasi goreng?
1. Banyak porsi: $s + n =$ [[50]]
2. Uang dalam ribuan rupiah: $12s + 15n =$ [[660]]
3. Kalikan yang pertama dengan 12: $12s + 12n =$ [[600]]
4. Kurangkan: $3n = 60$, jadi $n =$ [[20]] porsi.
### Hari berikutnya
Di kantin yang sama, besoknya terjual 40 porsi seharga Rp510.000. Lusa, soto terjual dua kali lebih banyak daripada besok dan nasi gorengnya sama. Berapa ribu rupiah pendapatan lusa?
jawab: 870
satuan: ribu rupiah
keliru: 30 | Itu banyak soto besok. Hitung dulu banyaknya lusa, lalu kalikan dengan harganya.
keliru: 1020 | Hanya sotonya yang dua kali lipat. Nasi gorengnya tetap.
keliru: 720 | Itu uang dari soto saja. Tambahkan nasi gorengnya.
bahas: Dari $s + n = 40$ dan $12s + 15n = 510$ didapat $3n = 30$, jadi $n = 10$ dan $s = 30$. Lusa ada 60 soto dan 10 nasi goreng: $12 \times 60 + 15 \times 10 = 720 + 150 = 870$.
:::

## Jebakan umum | Bukan salah hitung

:::jebakan
### Mencampur banyak dan harga
salah: $12s + 15n = 50$
benar: $12s + 15n = 660$
Ruas kiri menghitung uang, jadi ruas kanannya juga uang. Kedua ruas harus menghitung hal yang sama.
### Satuan yang bercampur
salah: $4w + h = 17$ dan $2w + 3h = 16.000$
benar: Keduanya ribuan, atau keduanya rupiah
Pilih satu satuan di awal, lalu kembalikan saat menulis jawaban.
### Jawaban yang tidak masuk akal
salah: Banyak perahu besar 7,5, selesai
benar: Banyak perahu harus bilangan cacah, jadi periksa lagi
Pecahan boleh untuk berat, bukan untuk banyak perahu.
:::

## Cek | Uji pemahamanmu

:::cek
Kandang berisi ayam dan kambing. Ada 25 kepala dan 68 kaki. Dengan $a$ banyak ayam dan $k$ banyak kambing, sistemnya adalah …
- [ ] $a + k = 68$ dan $2a + 4k = 25$
- [ ] $a + k = 25$ dan $4a + 2k = 68$
- [x] $a + k = 25$ dan $2a + 4k = 68$
- [ ] $2a + 4k = 25$ dan $a + k = 93$
Petunjuk: Satu ayam punya 1 kepala dan 2 kaki.
Pembahasan: Kepala: $a + k = 25$. Kaki: $2a + 4k = 68$. Kalau dilanjutkan, $2k = 18$, jadi ada 9 kambing dan 16 ayam.
:::

:::cek
Paket hemat berisi 3 tisu dan 2 sabun seharga Rp27.000. Paket keluarga berisi 3 tisu dan 5 sabun seharga Rp45.000. Harga satu tisu adalah …
- [ ] Rp6.000
- [ ] Rp12.000
- [ ] Rp15.000
- [x] Rp5.000
Petunjuk: Selisih kedua paket hanya 3 sabun.
Pembahasan: Selisihnya 3 sabun seharga Rp18.000, jadi satu sabun Rp6.000. Dua sabun Rp12.000, maka tiga tisu $27 - 12 = 15$ ribu rupiah dan satu tisu Rp5.000.
:::

:::cek
Rombongan lain berisi 60 orang memakai 13 perahu yang sama jenisnya, terisi penuh. Berapa perahu besarnya?
- [x] 4
- [ ] 8
- [ ] 9
- [ ] 6
Petunjuk: Mulai dari semua perahu kecil. Berapa orang yang belum kebagian tempat?
Pembahasan: Kalau semuanya kecil, muat $13 \times 4 = 52$ orang. Kurang 8 tempat, dan setiap penukaran menambah 2, jadi 4 perahu besar.
:::
