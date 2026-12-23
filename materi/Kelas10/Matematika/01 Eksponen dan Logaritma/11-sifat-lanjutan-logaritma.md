---
judul: Mengganti Basis
soal: 15
ringkas: Kalkulatormu hanya punya tombol log basis 10. Dengan satu pembagian, tombol itu cukup untuk semua basis.
pola: matematika
sampul: gambar/kalkulator-log.webp
skrip: pangkat
---

## Teka-teki | Tombolnya cuma satu

![Kalkulator dengan satu tombol log jingga, di sebelah catatan bertuliskan log 60 basis 5](gambar/kalkulator-log.webp)

Kamu perlu ${}^5\!\log 60$. Karena $5^2 = 25$ dan $5^3 = 125$, nilainya pasti di antara 2 dan 3. Namun, tombol di kalkulator hanya untuk basis 10.

:::tanya
Bagaimana mendapatkan logaritma basis 5 dari tombol basis 10?
:::

## Cari polanya | Ukur dengan batang lain

:::alat basis Berapa kali muat?
Batang biru adalah $\log a$. Batang jingga adalah $\log b$ yang diulang.
misi: sepuluh | Cari nilai ${}^2\!\log 10$
misi: tujuh | Dengan basis 7, cari numerus yang hasilnya tepat 2
misi: setengah | Temukan pasangan basis dan numerus yang hasilnya tepat 1,5
:::

## Kenapa begitu | Turunkan pangkatnya

Misalkan ${}^5\!\log 60 = x$, jadi $5^x = 60$. Ambil $\log$ di kedua ruas, lalu turunkan pangkatnya:

$$x \log 5 = \log 60$$
$$x = \frac{\log 60}{\log 5} \approx \frac{1,778}{0,699} \approx 2,54$$

Basis barunya bebas, asalkan sama di atas dan di bawah.

## Rumus dan syaratnya | Tiga akibatnya

:::rumus Mengganti basis
$${}^a\!\log b = \frac{{}^p\!\log b}{{}^p\!\log a}$$
$${}^a\!\log b = \frac{1}{{}^b\!\log a}$$
$${}^a\!\log b \times {}^b\!\log c = {}^a\!\log c$$

Basis baru $p$ harus positif dan bukan 1.
:::

## Contoh bertahap | Kali, lalu ganti basis

:::bertahap
### Rantai
Hitung ${}^2\!\log 5 \times {}^5\!\log 16$.
1. Numerus yang pertama sama dengan basis yang kedua, jadi keduanya menyambung.
2. Hasilnya ${}^2\!\log 16 = 4$.
### Menyatakan dengan huruf
Diketahui ${}^2\!\log 7 = q$. Nyatakan ${}^2\!\log 56$ dalam $q$.
1. $56 = 8 \times$ [[7]].
2. ${}^2\!\log 56 = {}^2\!\log 8 + {}^2\!\log 7$, dan ${}^2\!\log 8 =$ [[3]].
3. Jadi hasilnya $3 + q$.
### Basis yang berbeda
Hitung ${}^8\!\log 32$ dengan mengganti ke basis 2. Tulis dua angka di belakang koma.
jawab: 1,67
keliru: 4 | 4 adalah $32 : 8$. Yang dibagi logaritmanya.
keliru: 0,6 | Terbalik. Numerusnya di atas, basisnya di bawah.
bahas: $\frac{{}^2\!\log 32}{{}^2\!\log 8} = \frac53 \approx 1,67$.
:::

Kalau basis soalnya tidak cocok dengan yang diketahui, gantilah dulu. Misalnya dari ${}^2\!\log 7 = q$, didapat ${}^4\!\log 7 = \frac{q}{{}^2\!\log 4} = \frac q2$.

## Jebakan umum | Bagi yang mana?

:::jebakan
### Numerusnya yang dibagi
salah: ${}^4\!\log 64 = \log \frac{64}{4}$
benar: ${}^4\!\log 64 = \frac{\log 64}{\log 4}$
### Terbalik
salah: ${}^2\!\log 9 = \frac{\log 2}{\log 9}$
benar: ${}^2\!\log 9 = \frac{\log 9}{\log 2}$
Hasilnya harus lebih dari 3 karena $2^3 = 8$. Periksa dengan perkiraan seperti ini.
:::

## Cek | Uji pemahamanmu

:::cek
Nilai ${}^3\!\log 10 \times \log 9$ adalah …

- [ ] 9
- [ ] 3
- [ ] 30
- [x] 2

Petunjuk: $\log 9$ berarti basisnya 10, jadi keduanya menyambung.
Pembahasan: ${}^3\!\log 10 \times {}^{10}\!\log 9 = {}^3\!\log 9 = 2$.
:::

:::cek
Jika ${}^5\!\log 3 = m$, maka ${}^5\!\log 75$ adalah …

- [ ] $2m$
- [ ] $25 + m$
- [x] $2 + m$
- [ ] $25m$

Petunjuk: 75 adalah 25 kali 3.
Pembahasan: ${}^5\!\log 25 + {}^5\!\log 3 = 2 + m$.
:::

:::cek
Jika ${}^2\!\log 3 = r$, maka ${}^3\!\log 2$ adalah …

- [ ] $-r$
- [x] $\frac1r$
- [ ] $r$
- [ ] $1 - r$

Petunjuk: Basis dan numerusnya bertukar tempat.
Pembahasan: ${}^3\!\log 2 = \frac{1}{{}^2\!\log 3} = \frac1r$.
:::
