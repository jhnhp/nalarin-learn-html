---
judul: Memfaktorkan
soal: 1
ringkas: Kalau ubinnya bisa disusun menjadi persegi panjang, akar persamaannya langsung terbaca dari sisinya.
pola: matematika
sampul: gambar/ubin-meja.webp
skrip: kuadrat
---

## Teka-teki | Satu persegi panjang, tanpa sisa

![Ubin aljabar biru, jingga, dan hijau di meja; sebagian sudah tersusun menjadi persegi panjang](gambar/ubin-meja.webp)

Ubin biru berukuran $x \times x$, ubin jingga $x \times 1$, dan ubin hijau $1 \times 1$. Kamu punya 1 ubin biru, 7 ubin jingga, dan 10 ubin hijau. Semuanya harus tersusun menjadi satu persegi panjang.

:::tanya
Berapa ubin jingga yang ditaruh di kanan, dan berapa yang di bawah?
:::

## Cari polanya | Susun ubinnya

:::alat ubin Dari ubin menjadi persegi panjang
Ubin hijau mengisi pojoknya sendiri. Kamu cukup membagi ubin jingga.
misi: satu | Susun $x^2 + 7x + 10$
misi: dua | Susun $x^2 + 8x + 12$
misi: tiga | Susun $x^2 + 6x + 9$. Bentuk apa yang muncul?
:::

Lihat kedua sisinya. Pada $x^2 + 7x + 10$, sisinya $x + 5$ dan $x + 2$. Jumlah 5 dan 2 adalah 7, dan hasil kalinya 10.

## Kenapa begitu | Ubin jingga dijumlahkan, ubin hijau dikalikan

$$(x + p)(x + q) = x^2 + (p + q)x + pq$$

Ubin jingga ada $p$ di satu sisi dan $q$ di sisi lain, jadi seluruhnya $p + q$. Ubin hijau mengisi pojok berukuran $p \times q$.

## Rumus dan syaratnya | Dari faktor ke akar

:::rumus Memfaktorkan
Cari dua bilangan dengan $p + q = b$ dan $p \times q = c$, lalu tulis

$$x^2 + bx + c = (x + p)(x + q)$$
:::

:::definisi Sifat hasil kali nol
Kalau dua bilangan dikalikan hasilnya nol, salah satunya pasti nol. Jadi $(x + 5)(x + 2) = 0$ berarti $x = -5$ atau $x = -2$.
:::

Ubin tidak bisa menunjukkan bilangan negatif, tetapi caranya tetap sama: cari dua bilangan.

:::alat pasangan Cari dua bilangannya
misi: satu | Faktorkan $x^2 + 2x - 15$
misi: dua | Faktorkan $x^2 - 9x + 20$
misi: tiga | Faktorkan $x^2 - 3x - 28$
:::

## Contoh bertahap | Sampai koefisiennya bukan 1

Kalau $a$ bukan 1, cari dua bilangan yang jumlahnya $b$ dan hasil kalinya $a \times c$. Pakai keduanya untuk memecah suku tengah.

:::bertahap
### Tandanya berbeda
Selesaikan $x^2 + 3x - 18 = 0$.
1. Dua bilangan yang jumlahnya 3 dan hasil kalinya $-18$ adalah 6 dan $-3$.
2. Tulis faktornya: $(x + 6)(x - 3) = 0$.
3. Akarnya $x = -6$ atau $x = 3$.
### Koefisiennya 2
Selesaikan $2x^2 + 7x + 3 = 0$.
1. Hasil kali yang dicari $2 \times 3 =$ [[6]], dan jumlahnya 7.
2. Kedua bilangannya 1 dan [[6]].
3. Pecah suku tengahnya: $2x^2 + x + 6x + 3 = x(2x + 1) + 3(2x + 1)$.
4. Jadi $(2x + 1)(x + 3) = 0$. Akarnya $x = -\frac12$ atau $x =$ [[-3]].
### Coba sendiri
Selesaikan $x^2 - 11x + 28 = 0$. Tuliskan akar yang lebih besar.
jawab: 7
keliru: 4 | 4 memang akarnya, tetapi ada yang lebih besar.
keliru: -7 | Faktornya $x - 7$, dan nilainya nol saat $x = 7$.
bahas: $-4$ dan $-7$ berjumlah $-11$ dan hasil kalinya 28, jadi $(x - 4)(x - 7) = 0$. Akarnya 4 dan 7.
:::

## Jebakan umum | Sebelum membaca akarnya

:::jebakan
### Tanda akarnya terbalik
salah: $(x - 3)(x + 5) = 0$, jadi $x = -3$ atau $x = 5$
benar: $x = 3$ atau $x = -5$
Cari $x$ yang membuat setiap faktor bernilai nol.
### Ruas kanannya belum nol
salah: $(x - 2)(x + 1) = 4$, jadi $x - 2 = 4$
benar: $x^2 - x - 6 = 0$, lalu $(x - 3)(x + 2) = 0$
Sifat hasil kali nol hanya berlaku kalau ruas kanannya nol.
:::

## Cek | Uji pemahamanmu

:::cek
Bentuk faktor dari $x^2 - 5x - 24$ adalah …

- [ ] $(x + 8)(x - 3)$
- [ ] $(x - 6)(x + 4)$
- [x] $(x - 8)(x + 3)$
- [ ] $(x - 12)(x + 2)$

Petunjuk: Cari dua bilangan yang jumlahnya $-5$ dan hasil kalinya $-24$.
Pembahasan: $-8 + 3 = -5$ dan $-8 \times 3 = -24$. Pilihan pertama menghasilkan $+5x$.
:::

:::cek
Akar-akar $3x^2 - 10x - 8 = 0$ adalah …

- [x] 4 dan $-\frac23$
- [ ] $-4$ dan $\frac23$
- [ ] 12 dan $-2$
- [ ] 4 dan $-2$

Petunjuk: Cari dua bilangan yang jumlahnya $-10$ dan hasil kalinya $-24$.
Pembahasan: Bilangannya $-12$ dan 2. Hasilnya $3x(x - 4) + 2(x - 4) = (3x + 2)(x - 4)$, jadi akarnya $-\frac23$ dan 4.
:::

:::cek
Luas sebuah papan $x^2 + 9x + 14$ dm² dan lebarnya $x + 2$ dm. Panjang papan itu adalah …

- [ ] $x + 5$ dm
- [ ] $x + 9$ dm
- [ ] $x + 12$ dm
- [x] $x + 7$ dm

Petunjuk: Panjangnya adalah faktor yang satu lagi.
Pembahasan: 2 dan 7 berjumlah 9 dan hasil kalinya 14, jadi luasnya $(x + 2)(x + 7)$ dan panjangnya $x + 7$ dm.
:::
