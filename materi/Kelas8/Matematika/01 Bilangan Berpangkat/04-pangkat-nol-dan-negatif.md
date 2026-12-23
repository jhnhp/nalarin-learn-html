---
judul: Pangkat Nol dan Pangkat Negatif
soal: 2, 14
ringkas: Tidak ada "nol faktor" atau "minus dua faktor". Lalu apa arti pangkat nol dan negatif? Ikuti tangganya turun.
pola: matematika
sampul: gambar/buka-tangga.webp
---
## Teka-teki | Apa arti dua pangkat nol?

![Tangga turun bertulisan 8, 4, 2, lalu dua anak tangga bertanda tanya](gambar/buka-tangga.webp)

$2^3$ berarti ada tiga faktor 2. Lalu apa arti $2^0$? Dan apa mungkin ada $2^{-1}$?

:::tebak nol
Menurutmu, berapa nilai $2^0$?
- 0
- * 1
- 2
- Tidak ada nilainya
terbukti: Setiap turun satu pangkat, nilainya dibagi 2. Dari $2^1 = 2$ turun menjadi 1.
meleset: Setiap turun satu pangkat, nilainya dibagi 2. Dari $2^1 = 2$ turun menjadi 1, jadi $2^0 = 1$.
:::

## Cari polanya | Turunkan pangkatnya satu per satu

:::sim sim/pola-pangkat.html 640 Pola bilangan berpangkat
Ganti bilangan pokoknya menjadi 10, lalu turunkan pangkatnya sampai −3. Berapa nilainya? Coba juga dengan bilangan pokok −2.
:::

![Tangga menurun dari 2 pangkat 3 sama dengan 8, lalu 4, 2, 1, setengah, dan seperempat](gambar/tangga-pangkat.svg "Setiap turun satu anak tangga, nilainya dibagi 2."){520}

## Kenapa begitu | Aturan lama tetap harus cocok

$\dfrac{5^3}{5^3}$ pasti bernilai 1, karena bilangan dibagi dirinya sendiri. Menurut aturan pembagian, hasilnya $5^{3-3} = 5^0$. Supaya kedua cara cocok, $5^0$ harus 1.

Sekarang $\dfrac{5^2}{5^3}$. Dua pasang faktor dicoret, tersisa satu faktor 5 **di bawah**: $\dfrac15$. Menurut aturan pembagian, hasilnya $5^{2-3} = 5^{-1}$.

## Rumus dan syaratnya | Minus di pangkat berarti kebalikan

:::rumus Pangkat nol dan negatif
$$a^0 = 1$$
$$a^{-n} = \frac{1}{a^n}$$

Berlaku untuk semua $a \ne 0$, karena kita tidak bisa membagi dengan nol.
:::

:::contoh Dua huruf sekaligus
Tulis $\dfrac{p^{-3}q^2}{p^2q^{-4}}$ tanpa pangkat negatif.

1. Kurangkan pangkat $p$: $p^{-3-2} = p^{-5}$.
2. Kurangkan pangkat $q$: $q^{2-(-4)} = q^{2+4} = q^6$.
3. Ubah pangkat negatifnya: $p^{-5}q^6 = \dfrac{q^6}{p^5}$.

Jawaban: $\dfrac{q^6}{p^5}$
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Negatif dan nol bersama
Tentukan nilai $2^{-3} + 7^0$.
1. Pangkat negatif menjadi kebalikan: $2^{-3} = \dfrac{1}{2^3} = \dfrac18$.
2. Pangkat nol bernilai 1: $7^0 = 1$.
3. Jumlahkan: $\dfrac18 + 1 = 1\dfrac18$.
### Isi langkahnya
Tulis $10^{-2} + 10^0$ sebagai bilangan desimal.
1. $10^{-2}$ adalah kebalikan dari [[100]]
2. Dalam desimal, nilainya [[0,01]]
3. $10^0 =$ [[1]]
4. Jumlahnya [[1,01]]
### Giliranmu
Berapa nilai $\dfrac{3^2}{3^{-1}}$?
jawab: 27
keliru: 3 | Kamu menghitung $3^{2-1}$. Mengurangi $-1$ sama dengan menambah 1.
keliru: -27 | Pangkat negatif tidak membuat bilangannya negatif.
keliru: 9 | Itu baru $3^2$. Pembaginya $3^{-1} = \frac13$, dan membagi dengan $\frac13$ sama dengan mengalikan 3.
bahas: $3^{2-(-1)} = 3^3 = 27$.
:::

## Jebakan umum | Kebalikan, bukan lawan

:::jebakan
### Hasilnya dijadikan negatif
salah: $2^{-3} = -8$
benar: $2^{-3} = \dfrac18$
Di tangga tadi, nilainya makin kecil tetapi tidak pernah lewat dari nol.
### Pangkat nol dianggap nol
salah: $7^0 = 0$
benar: $7^0 = 1$
Pangkat nol adalah satu anak tangga di bawah $7^1$, dan $7 : 7 = 1$.
:::

## Cek | Uji pemahamanmu

:::cek
Nilai dari $3^{-2}$ adalah …

- [ ] $-9$
- [ ] $-6$
- [x] $\frac19$
- [ ] $\frac16$

Petunjuk: Pangkat negatif berarti kebalikan dari $3^2$.
Pembahasan: $3^{-2} = \dfrac{1}{3^2} = \dfrac19$. $\frac16$ muncul kalau $3^2$ dihitung $3 \times 2$.
:::

:::cek
Bentuk $\dfrac{m^2}{m^5}$ sama dengan …

- [x] $\dfrac{1}{m^3}$
- [ ] $m^3$
- [ ] $-m^3$
- [ ] $m^7$

Petunjuk: Kurangkan pangkatnya, lalu ubah pangkat negatif menjadi kebalikan.
Pembahasan: $m^{2-5} = m^{-3} = \dfrac{1}{m^3}$. Kamu juga bisa mencoret dua faktor $m$ di atas dan di bawah, sehingga tersisa tiga faktor $m$ di bawah.
:::

:::cek
Urutan dari yang terkecil adalah …

- [ ] $2^0,\ 2^{-2},\ 2^{-4}$
- [ ] $2^{-2},\ 2^{-4},\ 2^0$
- [ ] $2^0,\ 2^{-4},\ 2^{-2}$
- [x] $2^{-4},\ 2^{-2},\ 2^0$

Petunjuk: Tulis setiap bilangan sebagai pecahan.
Pembahasan: Nilainya $\frac1{16}$, $\frac14$, dan 1. Makin kecil pangkatnya, makin kecil nilainya.
:::
