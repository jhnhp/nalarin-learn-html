---
judul: Pangkat dari Pangkat
soal: 7, 16
ringkas: Pangkat di dalam kurung bertemu pangkat di luar kurung. Dijumlahkan atau dikalikan? Susun kelompoknya dan lihat sendiri.
pola: matematika
sampul: gambar/buka-baki.webp
skrip: berpangkat
---
## Teka-teki | Lima kuadrat, lalu dipangkatkan tiga

![Tiga kotak kayu, setiap kotak berisi dua balok bertanda 5](gambar/buka-baki.webp)

Tiga kotak, dan setiap kotak berisi dua faktor 5.

:::tanya
Dua soal ini mirip: $5^2 \times 5^3$ dan $(5^2)^3$. Kenapa hasilnya berbeda?
:::

## Cari polanya | Kelompok di dalam kelompok

:::alat kelompok Susun kelompok faktor 5
Pangkat di dalam kurung adalah isi satu kelompok. Pangkat di luar kurung adalah banyaknya kelompok.
misi: empat | Buat $5^{12}$ dengan 4 kelompok
misi: tiga | Buat $5^{12}$ lagi, kali ini dengan 3 kelompok
:::

## Kenapa begitu | Hitung isi semua kelompoknya

:::svg gambar/kelompok-pangkat.svg
latar: gambar/kelompok-pangkat.webp
Kelompok di dalam kelompok: banyak faktornya dikalikan.
:::

Tiga kelompok berisi dua faktor menghasilkan $3 \times 2 = 6$ faktor. Jadi pangkatnya **dikalikan**: $(5^2)^3 = 5^6$. Pada $5^2 \times 5^3$ tidak ada kelompok yang diulang, hanya digabung, sehingga hasilnya $5^5$.

Kalau di dalam kurung ada perkalian, setiap faktornya ikut dipangkatkan:

$$(2 \times 5)^3 = (2 \times 5)(2 \times 5)(2 \times 5) = 2^3 \times 5^3$$

## Rumus dan syaratnya | Tiga aturan dari satu ide

:::rumus Memangkatkan bilangan berpangkat
$$\left(a^m\right)^n = a^{m \times n}$$
$$(a \times b)^n = a^n \times b^n$$
$$\left(\frac{a}{b}\right)^n = \frac{a^n}{b^n}, \quad b \ne 0$$
:::

Aturan ini juga berguna untuk mencari pangkat yang belum diketahui. Kalau dua bilangan berpangkat nilainya sama dan bilangan pokoknya sama (positif dan bukan 1), pangkatnya pasti sama. Jadi, **samakan dulu bilangan pokoknya**.

:::contoh Mencari pangkat yang hilang
Tentukan nilai $x$ jika $9^x = 3^{x+4}$.

1. Tulis $9$ sebagai pangkat 3: $9 = 3^2$, sehingga $9^x = (3^2)^x = 3^{2x}$.
2. Sekarang bilangan pokoknya sama: $3^{2x} = 3^{x+4}$.
3. Samakan pangkatnya: $2x = x + 4$, jadi $x = 4$.
4. Periksa: $9^4 = 6.561$ dan $3^{4+4} = 3^8 = 6.561$. Cocok.

Jawaban: $x = 4$
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Angka dan huruf di dalam kurung
Sederhanakan $(3x^2)^3 \times x^5$.
1. Pangkatkan setiap faktor di dalam kurung: $(3x^2)^3 = 3^3 \times (x^2)^3$.
2. Kalikan pangkatnya: $(x^2)^3 = x^6$, sehingga hasilnya $27x^6$.
3. Kalikan dengan $x^5$: $27x^6 \times x^5 = 27x^{11}$.
### Isi langkahnya
Sederhanakan $(5p^3)^2 \times p$.
1. Kuadratkan angkanya: $5^2 =$ [[25]]
2. Kalikan pangkat hurufnya: $(p^3)^2$ menjadi $p$ pangkat [[6]]
3. Huruf $p$ di belakang sama dengan $p^1$. Pangkat $p$ seluruhnya [[7]]
### Cari pangkatnya
Diketahui $4^x = 2^{10}$. Berapa nilai $x$?
jawab: 5
keliru: 10 | Bilangan pokoknya belum sama. Tulis dulu 4 sebagai $2^2$.
keliru: 8 | Pangkatnya dikalikan, bukan dijumlahkan: $(2^2)^x = 2^{2x}$.
keliru: 20 | Persamaannya $2x = 10$, jadi 10 dibagi 2.
bahas: $4^x = (2^2)^x = 2^{2x}$, jadi $2x = 10$ dan $x = 5$.
:::

## Jebakan umum | Yang di dalam kurung ikut semua

:::jebakan
### Angka di depan huruf tertinggal
salah: $(3x)^2 = 3x^2$
benar: $(3x)^2 = 9x^2$
Ada dua kelompok $3x$, jadi angka 3 juga muncul dua kali.
### Pangkat dijumlahkan
salah: $(5^2)^3 = 5^5$
benar: $(5^2)^3 = 5^6$
Dijumlahkan hanya kalau dua bilangan berpangkat dikalikan.
:::

## Cek | Uji pemahamanmu

:::cek
Bentuk sederhana dari $(2y^4)^3$ adalah …

- [ ] $2y^{12}$
- [ ] $6y^{12}$
- [ ] $8y^7$
- [x] $8y^{12}$

Petunjuk: Angka 2 juga dipangkatkan tiga. Lalu pangkat $y$ dikalikan, bukan dijumlahkan.
Pembahasan: $2^3 \times (y^4)^3 = 8y^{12}$. $2y^{12}$ muncul kalau angka 2 lupa dipangkatkan, dan $8y^7$ kalau pangkatnya dijumlahkan.
:::

:::cek
Jika $5^{x+2} = 625$, nilai $x$ adalah …

- [ ] $1$
- [x] $2$
- [ ] $4$
- [ ] $6$

Petunjuk: $625 = 5 \times 5 \times 5 \times 5$.
Pembahasan: $625 = 5^4$, jadi $x + 2 = 4$ dan $x = 2$. Angka $4$ adalah nilai $x + 2$, bukan $x$.
:::

:::cek
Bentuk yang nilainya sama dengan $(3^2)^4$ adalah …

- [x] $9^4$
- [ ] $3^6$
- [ ] $9^8$
- [ ] $12^4$

Petunjuk: Hitung dulu yang di dalam kurung.
Pembahasan: $3^2 = 9$, jadi $(3^2)^4 = 9^4$. Dalam bilangan pokok 3, pangkatnya $2 \times 4 = 8$.
:::
