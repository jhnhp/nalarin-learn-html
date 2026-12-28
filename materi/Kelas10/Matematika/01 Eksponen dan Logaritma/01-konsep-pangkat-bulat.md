---
judul: Pangkat dan Sifatnya
soal: 2, 8
ringkas: Satu video dikirim ke tiga orang, lalu masing-masing mengirim ke tiga orang lagi. Dalam beberapa putaran, hitungannya meledak.
pola: matematika
sampul: gambar/berbagi-video.webp
skrip: pangkat
lama: sifat-dasar-eksponen
---

## Teka-teki | Video yang cepat menyebar

![Satu ponsel terhubung ke tiga ponsel, dan masing-masing terhubung ke tiga ponsel lagi](gambar/berbagi-video.webp)

Kamu mengirim video ke 3 teman. Setiap teman meneruskannya ke 3 orang baru, dan begitu seterusnya.

:::tanya
Berapa orang yang baru menerima video itu di putaran keempat?
:::

## Cari polanya | Setiap putaran dikali lagi

:::alat sebar Sebarkan videonya
Setiap titik adalah satu orang.
misi: lapan | Temukan banyak penerima di putaran keempat kalau setiap orang mengirim ke 3 orang
misi: dua | Dapatkan 64 penerima dengan dua cara yang berbeda
:::

Banyak penerima di putaran keempat adalah $3 \times 3 \times 3 \times 3$. Tulisan pendeknya $3^4$. Angka 3 disebut **basis**, dan 4 disebut **pangkat** atau **eksponen**.

## Kenapa begitu | Hitung saja faktornya

:::alat satukan Kali, bagi, dan pangkatkan
Setiap kotak adalah satu faktor $a$.
misi: tujuh | Kalikan dua pangkat sampai hasilnya $a^7$
misi: empat | Bagi dua pangkat sampai hasilnya $a^4$
misi: duabelas | Pangkatkan sebuah pangkat sampai hasilnya $a^{12}$
:::

Kalau dikali, faktornya digabung. Kalau dibagi, faktor yang sama saling mencoret. Kalau dipangkatkan, barisnya diulang.

## Rumus dan syaratnya | Lima sifat pangkat

:::rumus Sifat pangkat
$$a^m \times a^n = a^{m+n}$$
$$\frac{a^m}{a^n} = a^{m-n}, \quad a \neq 0$$
$$(a^m)^n = a^{m \times n}$$
$$(ab)^n = a^n b^n$$
$$\left(\frac{a}{b}\right)^n = \frac{a^n}{b^n}, \quad b \neq 0$$
:::

Dua sifat pertama hanya berlaku kalau **basisnya sama**.

## Contoh bertahap | Kerjakan per huruf

:::bertahap
### Kurung dulu
Sederhanakan $\dfrac{(3x^2y)^2}{x^3y}$.
1. Kuadratkan setiap faktor di dalam kurung: $3^2 \times x^4 \times y^2 = 9x^4y^2$.
2. Untuk $x$, pangkatnya $4 - 3 = 1$.
3. Untuk $y$, pangkatnya $2 - 1 = 1$.
4. Hasilnya $9xy$.
### Lengkapi pangkatnya
Sederhanakan $(5p^3q^2)^2 \times pq$.
1. Bilangannya $5^2 =$ [[25]].
2. Pangkat $p$ menjadi $3 \times 2 + 1 =$ [[7]].
3. Pangkat $q$ menjadi $2 \times 2 + 1 =$ [[5]].
### Coba sendiri
Bentuk $\dfrac{(2m^4)^3}{8m^5}$ sama dengan $m^k$. Berapa nilai $k$?
jawab: 7
keliru: 2 | $(m^4)^3$ berarti pangkatnya dikali, bukan ditambah.
keliru: 17 | Pembagian mengurangkan pangkat.
bahas: $(2m^4)^3 = 8m^{12}$, lalu $\frac{8m^{12}}{8m^5} = m^7$.
:::

## Jebakan umum | Pangkat yang salah tempat

:::jebakan
### Basisnya ikut dikali
salah: $2^3 \times 2^4 = 4^7$
benar: $2^3 \times 2^4 = 2^7$
Yang bertambah hanya banyak faktornya. Faktornya tetap 2.
### Bilangan di depan terlupa
salah: $(3x^2)^3 = 3x^6$
benar: $(3x^2)^3 = 27x^6$
Angka 3 juga ada di dalam kurung, jadi ikut dipangkatkan.
:::

## Cek | Uji pemahamanmu

:::cek
Bentuk sederhana $\dfrac{b^3 \times b^6}{b^4}$ adalah …

- [ ] $b^2$
- [x] $b^5$
- [ ] $b^{13}$
- [ ] $b^{14}$

Petunjuk: Jumlahkan pangkat di atas, lalu kurangi dengan pangkat di bawah.
Pembahasan: $3 + 6 - 4 = 5$, jadi hasilnya $b^5$.
:::

:::cek
Bentuk sederhana $(2a^2b)^4$ adalah …

- [ ] $2a^8b^4$
- [ ] $8a^8b^4$
- [ ] $16a^6b^5$
- [x] $16a^8b^4$

Petunjuk: Ketiga faktor di dalam kurung masing-masing dipangkatkan 4.
Pembahasan: $2^4 = 16$, $(a^2)^4 = a^8$, dan $b^4$ tetap.
:::

:::cek
Yang **tidak** bisa digabung menjadi satu pangkat dengan basis 5 adalah …

- [ ] $5^2 \times 5^3$
- [ ] $(5^2)^3$
- [x] $5^2 + 5^3$
- [ ] $5^3 : 5^2$

Petunjuk: Sifat pangkat berlaku untuk kali, bagi, dan pangkat.
Pembahasan: $5^2 + 5^3 = 25 + 125 = 150$, dan 150 bukan pangkat bulat dari 5.
:::
