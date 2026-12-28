---
judul: Mengganti Huruf dengan Angka
soal: 3, 13, 18, 20
ringkas: Sebuah bola bertuliskan negatif lima masuk ke mesin angka. Angka berapa yang keluar?
pola: matematika
sampul: gambar/mesin-angka.webp
skrip: luas
---
## Teka-teki | Apa yang keluar dari mesin?

![Mesin angka hijau dengan layar bertuliskan x kuadrat tambah 2x. Bola bertuliskan −5 ada di corongnya, dan bola bertanda tanya di nampan keluar](gambar/mesin-angka.webp)

Mesin ini mengganti setiap $x$ dengan angka di bola, lalu menghitungnya.

:::tebak mesin
Angka berapa yang keluar?
- $-35$
- $-15$
- * 15
- 35
terbukti: $(-5)^2 = 25$ dan $2 \times (-5) = -10$. Jumlahnya $25 - 10 = 15$.
meleset: Hitung satu per satu. $(-5)^2 = 25$, karena negatif dikali negatif menjadi positif. $2 \times (-5) = -10$. Jumlahnya $25 - 10 = 15$.
:::

## Cari polanya | Maju, lalu mundur

:::alat mesin Mesin angka
Pilih mesin dan masukannya. Tebak keluarannya sebelum bolanya dimasukkan.
misi: negatif | Masukkan $-5$ ke mesin $x^2 + 2x$
misi: kembar | Cari dua bilangan yang sama-sama keluar sebagai 8 dari mesin $x^2 + 2x$
misi: balik | Mesin $3x - 4$ mengeluarkan 11. Bilangan apa yang masuk?
:::

## Kenapa begitu | Mundur berarti melawan setiap langkah

:::svg gambar/balik-langkah.svg
Ongkos kirim 8.000 rupiah ditambah 3.000 rupiah per kg. Totalnya 29.000 rupiah, jadi beratnya 7 kg.
:::

Untuk mundur, urutannya dibalik. Tambah dilawan kurang, kali dilawan bagi.

## Rumus dan syaratnya | Pakai kurung waktu mengganti

:::definisi Substitusi
Substitusi berarti mengganti variabel dengan nilainya. Huruf yang sama diganti dengan bilangan yang sama.

Beri kurung pada nilai negatif. Hitung pangkat dulu, lalu kali dan bagi, lalu tambah dan kurang.
:::

## Contoh bertahap | Dari dua huruf sampai mundur

:::bertahap
### Dua huruf
Berapa nilai $3a^2 - 2b$ untuk $a = -2$ dan $b = 5$?
1. Ganti hurufnya: $3 \times (-2)^2 - 2 \times 5$.
2. Pangkat dulu: $(-2)^2 = 4$.
3. $3 \times 4 - 2 \times 5 = 12 - 10 = 2$
### Tanpa mencari x dan y
Diketahui $x + 2y = 6$. Berapa nilai $5x + 10y - 3$?
1. $5x + 10y$ sama dengan [[5]] kali $(x + 2y)$.
2. Nilainya $5 \times 6 =$ [[30]].
3. Dikurangi 3 menjadi [[27]].
### Giliranmu
Persegi panjang berukuran $3x + 1$ cm kali $x + 2$ cm. Kelilingnya 38 cm. Berapa luasnya?
satuan: cm²
jawab: 78
keliru: 4 | Itu nilai $x$. Masukkan ke panjang dan lebarnya, lalu kalikan.
keliru: 19 | Itu panjang ditambah lebar. Cari dulu nilai $x$.
bahas: Kelilingnya $2(4x + 3) = 8x + 6$. Mundur dari 38: $38 - 6 = 32$, lalu $32 : 8 = 4$. Jadi $x = 4$, ukurannya 13 cm kali 6 cm, dan luasnya 78 cm².
:::

## Jebakan umum | Tanda negatif dan kurung

:::jebakan
### Kuadrat bilangan negatif
salah: $(-3)^2 = -9$
benar: $(-3)^2 = 9$
Yang dikuadratkan $-3$ seluruhnya, termasuk tandanya.
### Mengurangi hasil yang negatif
salah: $10 - 2 \times (-4) = 2$
benar: $10 - 2 \times (-4) = 18$
$2 \times (-4) = -8$, dan $10 - (-8) = 18$.
:::

## Cek | Uji pemahamanmu

:::cek
Nilai $5 - 3x$ untuk $x = -2$ adalah …

- [ ] $-1$
- [x] 11
- [ ] $-4$
- [ ] 4

Petunjuk: Tulis dengan kurung: $5 - 3 \times (-2)$.
Pembahasan: $3 \times (-2) = -6$, jadi $5 - (-6) = 11$.
:::

:::cek
Nilai $p^2 - 4p$ untuk $p = -3$ adalah …

- [ ] $-21$
- [ ] $-3$
- [x] 21
- [ ] 3

Petunjuk: $(-3)^2$ bernilai positif.
Pembahasan: $(-3)^2 = 9$ dan $4 \times (-3) = -12$, jadi $9 - (-12) = 21$.
:::

:::cek
Suhu Celsius diubah ke Fahrenheit dengan rumus $F = 1,8C + 32$. Suhu 35 °C sama dengan … °F

- [x] 95
- [ ] 63
- [ ] 68,8
- [ ] 120,6

Petunjuk: Kalikan dulu, baru tambahkan 32.
Pembahasan: $1,8 \times 35 = 63$, lalu $63 + 32 = 95$. Sumber rumusnya [Wikipedia](https://en.wikipedia.org/wiki/Fahrenheit).
:::
