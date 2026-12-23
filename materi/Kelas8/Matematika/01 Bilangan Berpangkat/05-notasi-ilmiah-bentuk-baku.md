---
judul: Bentuk Baku
soal: 4, 11, 17, 18
ringkas: Satu angka nol yang terlewat membuat hasilnya meleset 10 kali lipat. Ini cara ilmuwan menulis bilangan raksasa dan bilangan mungil.
pola: matematika
sampul: gambar/bulan-dan-sel-darah.webp
skrip: berpangkat
---
## Teka-teki | Cari nol yang hilang

[Bulan](https://science.nasa.gov/moon/facts/) berjarak sekitar 384.400.000 m. Garis tengah [sel darah merah](https://openstax.org/books/anatomy-and-physiology/pages/18-3-erythrocytes) sekitar 0,000007 m.

![Bulan dan beberapa sel darah merah berbentuk cakram cekung di langit gelap](gambar/bulan-dan-sel-darah.webp "Ilustrasi. Ukuran keduanya tidak sebanding.")

:::tanya
Massa Bumi kira-kira 6.000.000.000.000.000.000.000 ton. Berapa banyak nolnya, dan seberapa yakin kamu tidak salah hitung?
:::

## Cari polanya | Geser komanya, catat langkahnya

:::alat koma Pindahkan koma sampai pas
Nilainya tidak berubah, karena setiap geseran diimbangi pangkat 10.
misi: besar | Tulis jarak Bulan dengan bilangan depan di antara 1 dan 10
misi: kecil | Lakukan hal yang sama untuk sel darah merah
:::

## Kenapa begitu | Satu geseran, satu faktor 10

![Koma pada 384.400.000 digeser 8 angka ke kiri menjadi 3,844 kali 10 pangkat 8. Koma pada 0,000007 digeser 6 angka ke kanan menjadi 7 kali 10 pangkat negatif 6](gambar/geser-koma.svg "Banyaknya angka yang dilewati koma menjadi pangkat 10."){520}

Koma yang pindah satu angka ke kiri membagi bilangan depannya dengan 10. Supaya nilainya tetap, kita kalikan lagi dengan 10. Karena itu, banyaknya geseran sama dengan pangkatnya.

## Rumus dan syaratnya | Tepat satu angka di depan koma

:::definisi Bentuk baku
$$a \times 10^n, \quad 1 \le a < 10$$

$n$ bilangan bulat. Untuk bilangan 10 atau lebih, $n$ positif. Untuk bilangan di antara 0 dan 1, $n$ negatif.
:::

:::sim sim/skala-semesta.html 640 Dari atom sampai Tata Surya
Geser penggarisnya dan temukan benda di setiap ukuran. Lalu ubah 0,00012 ke bentuk baku di bukumu, dan cocokkan dengan kotak di bagian bawah.
:::

:::info Catatan buku
- Halaman 38 menulis massa Bumi $6 \times 10^{18}$ ton. Nolnya ada 21, jadi [seharusnya](https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html?level=1) $6 \times 10^{21}$ ton.
- Halaman 26 menulis jarak Matahari ke Bumi $1,5 \times 10^9$ km. [Yang benar](https://science.nasa.gov/sun/facts) $1,5 \times 10^8$ km.
- Halaman 39 menulis syarat $1 < a < 10$. Sebenarnya $a$ boleh 1, misalnya $1 \times 10^6$.
:::

## Contoh bertahap | Kalikan dan bagi per bagian

:::bertahap
### Hasil yang perlu dirapikan
Hitung $(5 \times 10^7) \times (3 \times 10^{-3})$ dalam bentuk baku.
1. Kalikan bilangan depannya: $5 \times 3 = 15$.
2. Kalikan pangkat 10-nya: $10^7 \times 10^{-3} = 10^{7-3} = 10^4$.
3. $15 \times 10^4$ belum baku, karena 15 lebih dari 10. Tulis $15 = 1,5 \times 10$.
4. Gabungkan: $1,5 \times 10 \times 10^4 = 1,5 \times 10^5$.
### Matahari dan Bulan
Garis tengah Matahari sekitar $1,4 \times 10^9$ m, dan garis tengah Bulan sekitar $3,5 \times 10^6$ m. Berapa kali lebih besar garis tengah Matahari?
1. Bagi bilangan depannya: $1,4 : 3,5 =$ [[0,4]]
2. Bagi pangkat 10-nya: 10 pangkat [[3]]
3. Gabungkan. Garis tengah Matahari sekitar [[400]] kali garis tengah Bulan.
### Tumpukan kertas
Tebal selembar kertas $1 \times 10^{-4}$ m. Berapa meter tebal tumpukan berisi $5 \times 10^5$ lembar?
jawab: 50
satuan: m
keliru: 5 | Periksa pangkatnya: $-4 + 5 = 1$, jadi masih ada satu faktor 10.
keliru: 500 | Pangkat 10-nya $-4 + 5 = 1$, bukan 2.
bahas: $(1 \times 5) \times 10^{-4+5} = 5 \times 10^1 = 50$ m.
:::

Jarak Matahari juga sekitar 400 kali jarak Bulan. Karena itu keduanya tampak hampir sama besar di langit, dan Bulan bisa menutupi Matahari saat gerhana.

## Jebakan umum | Nilainya benar, tetapi belum baku

:::jebakan
### Bilangan depannya kebesaran
salah: $83 \times 10^{-4}$ sudah baku
benar: $8,3 \times 10^{-3}$
Nilainya sama, tetapi 83 tidak berada di antara 1 dan 10.
### Tanda pangkatnya terbalik
salah: $0,0083 = 8,3 \times 10^3$
benar: $0,0083 = 8,3 \times 10^{-3}$
Bilangan yang kurang dari 1 selalu punya pangkat negatif.
:::

## Cek | Uji pemahamanmu

:::cek
Bentuk baku dari 0,00291 adalah …

- [ ] $29,1 \times 10^{-4}$
- [ ] $0,291 \times 10^{-2}$
- [x] $2,91 \times 10^{-3}$
- [ ] $2,91 \times 10^3$

Petunjuk: Geser koma sampai di depannya tinggal satu angka yang bukan nol. Pangkatnya positif atau negatif?
Pembahasan: Koma pindah 3 angka ke kanan, jadi $0,00291 = 2,91 \times 10^{-3}$. Dua pilihan pertama nilainya sama, tetapi bilangan depannya tidak di antara 1 dan 10.
:::

:::cek
Sebuah satelit TV berada $3,6 \times 10^7$ m di atas Bumi. Sinyalnya merambat dengan kecepatan $3 \times 10^8$ m/s. Berapa lama sinyal itu sampai ke Bumi?

- [ ] $1,08 \times 10^{16}$ detik
- [ ] $1,2 \times 10^{15}$ detik
- [ ] $1,2 \times 10^1$ detik
- [x] $1,2 \times 10^{-1}$ detik

Petunjuk: Waktu adalah jarak dibagi kecepatan. Kurangkan pangkat 10-nya: $7 - 8$.
Pembahasan: $\dfrac{3,6 \times 10^7}{3 \times 10^8} = 1,2 \times 10^{-1} = 0,12$ detik. $1,08 \times 10^{16}$ muncul kalau jarak dikalikan dengan kecepatan.
:::

:::cek
Bilangan mana yang paling besar?

- [ ] $9,8 \times 10^4$
- [x] $1,2 \times 10^6$
- [ ] $7 \times 10^5$
- [ ] $5,5 \times 10^{-7}$

Petunjuk: Bandingkan pangkat 10-nya dulu.
Pembahasan: $10^6$ paling besar, jadi $1,2 \times 10^6$ menang walaupun angka depannya paling kecil.
:::
