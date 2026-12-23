---
judul: Kuartil dan Jangkauan Antarkuartil
soal: 10, 11
ringkas: Tiga potongan membagi data terurut menjadi empat bagian sama banyak. Separuh yang di tengah tidak terganggu pencilan.
pola: matematika
sampul: gambar/cokelat.webp
skrip: data
lama: jangkauan-interkuartil-iqr
---
## Teka-teki | Berapa kali memotong?

![Sebatang cokelat panjang di talenan dan sebilah pisau](gambar/cokelat.webp)

Cokelat ini akan dibagi menjadi empat bagian sama panjang.

:::tebak potongan
Berapa kali cokelat itu dipotong melintang?
- 2 kali
- * 3 kali
- 4 kali
terbukti: Tiga potongan menghasilkan empat bagian. Ketiga potongan pada data disebut kuartil.
meleset: Empat bagian berjajar dipisahkan oleh tiga potongan. Pada data, ketiganya disebut kuartil.
:::

## Cari polanya | Potong datanya menjadi empat

:::alat potong Tiga potongan
Geser ketiga potongan sampai setiap bagian berisi data sama banyak. Potongan boleh tepat di sebuah data atau di antara dua data.
misi: genap | Potong 8 data dengan tepat
misi: ganjil | Potong 7 data dengan tepat
:::

## Kenapa begitu | Median dipakai tiga kali

Potong dulu di median, namanya $Q_2$. Lalu cari median separuh kiri, $Q_1$, dan median separuh kanan, $Q_3$. Kalau banyak datanya ganjil, median tidak ikut ke separuh mana pun.

## Rumus dan syaratnya | Lebar separuh yang di tengah

:::definisi Kuartil
$Q_1$ kuartil bawah, $Q_2$ median, dan $Q_3$ kuartil atas. Datanya harus sudah terurut.
:::

:::rumus Jangkauan antarkuartil dan simpangan kuartil
$$JAK = Q_3 - Q_1$$
$$\text{simpangan kuartil} = \frac12 (Q_3 - Q_1)$$
:::

Kalkulator atau aplikasi tabel kadang memakai cara lain, jadi hasilnya bisa sedikit berbeda.

:::info Catatan buku
Contoh 6.1 di halaman 281 membagi 10 data menjadi empat kelompok berisi dua data. Angka 72 dan 86 tidak masuk kelompok mana pun, karena keduanya menjadi $Q_1$ dan $Q_3$. Nilai kuartilnya sudah benar.
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Delapan data
Tentukan kuartil dari 21, 14, 17, 30, 25, 19, 12, 22.
1. Urutkan: 12, 14, 17, 19, 21, 22, 25, 30.
2. $Q_2 = (19 + 21) : 2 = 20$.
3. Separuh kiri 12, 14, 17, 19, jadi $Q_1 = (14 + 17) : 2 = 15,5$.
4. Separuh kanan 21, 22, 25, 30, jadi $Q_3 = (22 + 25) : 2 = 23,5$.
### Sembilan data
Data terurut: 3, 5, 6, 8, 10, 13, 14, 18, 21.
1. $Q_2$ adalah data ke-5, yaitu [[10]]
2. Separuh kiri 3, 5, 6, 8. Jadi $Q_1 =$ [[5,5]]
3. Separuh kanan 13, 14, 18, 21. Jadi $Q_3 =$ [[16]]
4. Jangkauan antarkuartilnya $16 - 5,5 =$ [[10,5]]
### Giliranmu
Data terurut: 31, 33, 36, 38, 40, 43, 45, 47, 52, 55. Berapa jangkauan antarkuartilnya?
jawab: 11
keliru: 24 | Itu jangkauan, dari data terbesar dan terkecil.
keliru: 41,5 | Itu mediannya. Cari juga median setiap separuhnya.
keliru: 5,5 | Itu simpangan kuartil. Jangan dibagi dua.
bahas: Separuh kiri 31, 33, 36, 38, 40, jadi $Q_1 = 36$. Separuh kanan 43, 45, 47, 52, 55, jadi $Q_3 = 47$. Hasilnya $47 - 36 = 11$.
:::

## Jebakan umum | Separuh yang mana?

:::jebakan
### Median ikut dihitung lagi
salah: Data 2, 4, 7, 9, 12: separuh kirinya 2, 4, 7
benar: Data 2, 4, 7, 9, 12: separuh kirinya 2, 4
Pada data ganjil, median ditinggalkan di tengah.
### Membagi jarak, bukan banyak data
salah: Data dari 0 sampai 40, jadi $Q_1$ pasti 10
benar: $Q_1$ dicari dari urutan datanya
Setiap bagian sama banyak datanya, belum tentu sama lebar.
:::

## Cek | Uji pemahamanmu

:::cek
Kuartil bawah dari 9, 4, 12, 7, 15, 20, 6 adalah …

- [ ] 7
- [ ] 4
- [ ] 6,5
- [x] 6

Petunjuk: Urutkan, cari mediannya, lalu lihat tiga data di kirinya.
Pembahasan: Urutannya 4, 6, 7, 9, 12, 15, 20. Mediannya 9. Separuh kirinya 4, 6, 7, jadi $Q_1 = 6$. Hasil 6,5 muncul kalau 9 ikut dihitung.
:::

:::cek
Sekumpulan data mempunyai $Q_1 = 18$, $Q_3 = 30$, dan jangkauan 40. Simpangan kuartilnya …

- [ ] 12
- [x] 6
- [ ] 20
- [ ] 24

Petunjuk: Jangkauan tidak dipakai di sini.
Pembahasan: Jangkauan antarkuartilnya $30 - 18 = 12$. Simpangan kuartil separuhnya, yaitu 6.
:::

:::cek
Data terurut: 2, 5, 7, 8, 10, 13, 16, 20. Angka 20 diganti menjadi 90. Jangkauan antarkuartilnya …

- [ ] bertambah 70
- [ ] bertambah 35
- [x] tetap
- [ ] berkurang

Petunjuk: Apakah angka terbesar dipakai untuk menghitung $Q_1$ atau $Q_3$?
Pembahasan: $Q_1 = 6$ dan $Q_3 = 14,5$ sebelum dan sesudah diganti. Yang bertambah 70 adalah jangkauannya.
:::
