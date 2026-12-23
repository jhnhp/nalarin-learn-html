---
judul: Median dan Modus
soal: 2, 3, 5, 8, 16, 17
ringkas: Median adalah data yang duduk di tengah. Modus adalah data yang paling sering muncul. Keduanya menjawab pertanyaan yang berbeda.
pola: matematika
sampul: gambar/kelereng-kantong.webp
---
## Teka-teki | Rata-rata warna?

![Kantong kain dan kelereng biru, jingga, hijau, dan merah di meja](gambar/kelereng-kantong.webp)

Kelereng ini datanya, dan yang dicatat adalah warnanya.

:::tebak warna
Ukuran mana yang bisa dipakai untuk data warna ini?
- Mean
- Median
- * Modus
terbukti: Warna tidak bisa dijumlahkan atau diurutkan dari kecil ke besar. Yang bisa dilakukan hanya menghitung mana yang terbanyak: biru.
meleset: Warna tidak bisa dijumlahkan atau diurutkan dari kecil ke besar. Kita hanya bisa mencari yang terbanyak: biru.
:::

## Cari polanya | Tambah dan hapus titiknya

:::sim sim/pusat-data.html 640 Mean, median, dan modus
Tekan di atas angka untuk menambah data. Tekan titiknya untuk menghapus. Coba buat data yang punya dua modus.
:::

## Kenapa begitu | Median membagi dua sama banyak

:::svg gambar/median-tengah.svg
Ganjil: ada satu data di tengah. Genap: ada dua data di tengah, jadi ambil titik tengahnya.
:::

Di kiri dan kanan median, banyak datanya sama. Karena itu datanya harus diurutkan dulu.

## Rumus dan syaratnya | Urutkan, lalu cari tengahnya

:::rumus Median dari $n$ data terurut
$n$ ganjil: data ke-$\frac{n + 1}{2}$

$n$ genap: rata-rata data ke-$\frac{n}{2}$ dan data sesudahnya
:::

:::definisi Modus
Nilai yang paling sering muncul. Sebuah data bisa punya satu modus, lebih dari satu, atau tidak punya.
:::

:::svg gambar/kelereng-hitung.svg
latar: gambar/kelereng.webp
Kelereng tadi dikelompokkan menurut warnanya. Modusnya biru.
:::

:::info Catatan buku
Halaman 263 menulis modusnya "bulan Juli 2021 sebesar 9.651". Modusnya adalah Juli. Angka 9.651 adalah frekuensinya, yaitu banyak kasus di bulan itu.

Halaman 266 menyebut median data genap berada di luar kumpulan data. Itu tidak selalu benar. Median 3, 5, 5, dan 8 adalah 5, dan 5 ada di datanya.
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Lima data
Tentukan median dan modus dari 23, 17, 30, 17, 28.
1. Urutkan: 17, 17, 23, 28, 30.
2. Data ke-3 ada di tengah, jadi mediannya 23.
3. Yang muncul dua kali hanya 17, jadi modusnya 17.
### Data dalam tabel
Nilai 6 ada 3 siswa, nilai 7 ada 4 siswa, nilai 8 ada 5 siswa, dan nilai 9 ada 2 siswa. Berapa mediannya?
1. Banyak siswa 14, jadi yang di tengah adalah data ke-7 dan ke-8.
2. Nilai 6 dan 7 mengisi data ke-1 sampai ke-7. Data ke-7 bernilai [[7]] dan data ke-8 bernilai [[8]]
3. Mediannya $(7 + 8) : 2 =$ [[7,5]]
### Giliranmu
Enam data sudah terurut: 4, 6, $n$, 11, 13, 15. Mediannya 10. Berapa nilai $n$?
jawab: 9
keliru: 10 | Mediannya titik tengah antara $n$ dan 11, bukan $n$ itu sendiri.
keliru: 8,5 | Data ketiga dan keempat yang di tengah: $n$ dan 11.
bahas: $(n + 11) : 2 = 10$, jadi $n + 11 = 20$ dan $n = 9$.
:::

## Jebakan umum | Tengah dari apa?

:::jebakan
### Lupa mengurutkan
salah: Median 8, 2, 9, 4, 5 adalah 9
benar: Urutannya 2, 4, 5, 8, 9, jadi mediannya 5
Yang dicari tengah setelah diurutkan.
### Menyebut frekuensi sebagai modus
salah: Nilai 7 muncul 12 kali, jadi modusnya 12
benar: Nilai 7 muncul 12 kali, jadi modusnya 7
Modus adalah datanya. Frekuensi hanya cara menemukannya.
:::

## Cek | Uji pemahamanmu

:::cek
Modus dari 3, 8, 5, 3, 8, 6, 1 adalah …

- [ ] 3
- [ ] 5
- [x] 3 dan 8
- [ ] Tidak ada

Petunjuk: Hitung berapa kali setiap nilai muncul.
Pembahasan: Nilai 3 dan 8 sama-sama muncul dua kali. Nilai lainnya hanya sekali.
:::

:::cek
Tinggi delapan tanaman (cm): 12, 9, 15, 11, 20, 14, 9, 18. Mediannya …

- [x] 13 cm
- [ ] 15,5 cm
- [ ] 13,5 cm
- [ ] 14 cm

Petunjuk: Urutkan dulu, lalu ambil data ke-4 dan ke-5.
Pembahasan: Urutannya 9, 9, 11, 12, 14, 15, 18, 20. Mediannya $(12 + 14) : 2 = 13$. Hasil 15,5 muncul kalau datanya belum diurutkan.
:::

:::cek
Banyak saudara siswa di satu kelas: 0 saudara ada 4 siswa, 1 saudara ada 7 siswa, 2 saudara ada 6 siswa, dan 3 saudara ada 2 siswa. Mediannya …

- [ ] 1,5
- [ ] 2
- [ ] 7
- [x] 1

Petunjuk: Ada 19 siswa. Siswa ke berapa yang di tengah?
Pembahasan: Yang di tengah siswa ke-10. Data ke-1 sampai ke-4 bernilai 0 dan data ke-5 sampai ke-11 bernilai 1. Hasil 1,5 muncul kalau banyak siswanya diabaikan.
:::
