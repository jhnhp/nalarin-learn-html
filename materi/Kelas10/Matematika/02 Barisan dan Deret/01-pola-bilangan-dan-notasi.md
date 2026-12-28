---
judul: Menebak Suku Berikutnya
soal: 5
ringkas: Tiga susunan batu sudah jadi. Dari pola tambahannya, kamu bisa tahu isi susunan yang belum dibuat.
pola: matematika
sampul: gambar/pola-batu.webp
skrip: barisan
---

## Teka-teki | Batu di taman

![Tiga susunan batu putih berbentuk tanda tambah berisi 1, 5, dan 9 batu, lalu tempat kosong bertanda tanya](gambar/pola-batu.webp)

Susunan pertama berisi 1 batu, lalu 5, lalu 9.

:::tanya
Berapa batu yang diperlukan untuk susunan keempat? Bagaimana dengan yang keseratus?
:::

## Cari polanya | Lihat tambahannya

:::alat pola Tebak susunan ke-5
Hitung selisih dari susunan ke susunan sebelum menebak.
misi: tambah | Tebak dengan tepat pola tanda tambah
misi: segitiga | Tebak dengan tepat pola segitiga
misi: persegi | Tebak dengan tepat pola persegi
:::

## Kenapa begitu | Nomor urut menentukan isinya

:::definisi Barisan bilangan
Bilangan yang diurutkan dengan aturan tertentu. Setiap bilangan disebut **suku**. Suku ke-$n$ ditulis $U_n$, jadi $U_1$ adalah suku pertama.
:::

Pada tanda tambah, setiap susunan mendapat 4 batu baru. Susunan ke-$n$ sudah mendapat tambahan $n - 1$ kali, jadi $U_n = 1 + 4(n - 1) = 4n - 3$. Yang keseratus berisi 397 batu.

## Rumus dan syaratnya | Tiga jenis aturan

| Barisan | Aturannya | Jenisnya |
|---|---|---|
| 7, 11, 15, 19, … | selalu ditambah 4 | **aritmetika** |
| 2, 10, 50, 250, … | selalu dikali 5 | **geometri** |
| 1, 4, 9, 16, … | $n^2$ | bukan keduanya |

Periksa **semua** selisihnya. Dua selisih pertama yang sama belum cukup.

## Contoh bertahap | Dari rumus ke suku, dan sebaliknya

:::bertahap
### Rumusnya diketahui
Diketahui $U_n = n^2 + 2n$. Tentukan $U_1$, $U_2$, dan $U_{10}$.
1. $U_1 = 1 + 2 = 3$.
2. $U_2 = 4 + 4 = 8$.
3. $U_{10} = 100 + 20 = 120$.
### Mencari aturannya
Barisan 3, 5, 9, 15, 23, …
1. Selisihnya 2, 4, 6, lalu [[8]].
2. Selisih berikutnya [[10]].
3. Jadi suku ke-6 adalah [[33]].
### Suku ke berapa?
Diketahui $U_n = 5n - 2$. Suku ke berapa yang nilainya 73?
jawab: 15
keliru: 363 | Itu $U_{73}$. Yang diketahui nilainya, bukan nomornya.
keliru: 14,2 | Angka 2 ditambahkan ke 73, bukan dikurangkan.
bahas: $5n - 2 = 73$, jadi $5n = 75$ dan $n = 15$.
:::

:::cerita
### Masa kecil · Angka baru di pelabuhan
gambar: gambar/kitab-angka.webp Kitab tua berisi angka 0 sampai 9, keping perak, dan timbangan saudagar
Leonardo dari Pisa, yang kini dikenal sebagai Fibonacci, belajar berhitung di Bugia, kota pelabuhan di Aljazair. Di sana ia mengenal angka Hindu-Arab yang jauh lebih mudah dipakai menghitung.
### 1202 · Soal kelinci
gambar: gambar/kelinci.webp Sepasang kelinci dewasa dan sepasang anaknya di halaman berpagar batu
Dalam buku *Liber abaci*, ia bertanya: dari sepasang kelinci, ada berapa pasang setelah setahun? Banyaknya setiap bulan membentuk 1, 1, 2, 3, 5, 8, 13. Setiap suku adalah jumlah dua suku sebelumnya.
### Sekarang · Di tengah bunga
gambar: gambar/bunga-matahari.webp Bunga matahari dari dekat, dengan biji yang tersusun dalam spiral
Biji bunga matahari tersusun dalam spiral. Dalam penelitian yang melibatkan ratusan bunga, banyak spiralnya sering berupa bilangan Fibonacci, misalnya 34 dan 55.
### Sumber
Sumber: [MacTutor, Universitas St Andrews](https://mathshistory.st-andrews.ac.uk/Biographies/Fibonacci/) dan [Royal Society Open Science, 2016](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4892450/).
:::

## Jebakan umum | Terlalu cepat menyimpulkan

:::jebakan
### Hanya melihat dua suku pertama
salah: 2, 4, 8, … pasti ditambah 2
benar: 2, 4, 8, … selisihnya 2 lalu 4, jadi bukan aritmetika
### Nomor dan nilai tertukar
salah: $U_3 = 9$ berarti suku ke-9 nilainya 3
benar: $U_3 = 9$ berarti suku ke-3 nilainya 9
:::

## Cek | Uji pemahamanmu

:::cek
Barisan yang bedanya tetap adalah …

- [ ] 1, 3, 9, 27, …
- [x] 20, 17, 14, 11, …
- [ ] 1, 2, 4, 7, …
- [ ] 64, 32, 16, 8, …

Petunjuk: Hitung selisih setiap dua suku yang berdekatan.
Pembahasan: 20, 17, 14, 11 selalu berkurang 3. Selisih boleh negatif, asal tetap.
:::

:::cek
Suku ke-6 dari $U_n = 2^n - 1$ adalah …

- [ ] 11
- [ ] 31
- [ ] 64
- [x] 63

Petunjuk: Ganti $n$ dengan 6.
Pembahasan: $2^6 - 1 = 64 - 1 = 63$.
:::

:::cek
Batang korek disusun menjadi deretan persegi yang bersambung: 4, 7, 10, … batang. Rumusnya adalah …

- [x] $U_n = 3n + 1$
- [ ] $U_n = 4n$
- [ ] $U_n = n + 3$
- [ ] $U_n = 4n + 3$

Petunjuk: Setiap persegi baru memerlukan 3 batang. Uji rumusnya untuk $n = 1$.
Pembahasan: $U_1 = 3 + 1 = 4$ dan $U_2 = 6 + 1 = 7$. Keduanya cocok.
:::
