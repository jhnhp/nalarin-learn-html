---
judul: Mengalikan Dua Suku Dua
ringkas: Kebun persegi diperlebar ke kanan dan ke depan. Berapa luasnya sekarang?
pola: matematika
sampul: gambar/kebun.webp
skrip: luas
---
## Teka-teki | Kebunnya diperlebar ke dua arah

![Kebun dari atas. Petak kubis hijau berbentuk persegi, petak tomat di kanannya, petak kubis ungu di depannya, dan petak kecil bunga jingga di pojok](gambar/kebun.webp)

Kebun kubis hijau itu persegi dengan sisi $x$ m. Kebunnya lalu diperlebar 4 m ke kanan dan 2 m ke depan.

:::tebak kebun
Luas seluruhnya sekarang, dalam m², adalah …
- $x^2 + 8$
- $x^2 + 6$
- * $x^2 + 6x + 8$
terbukti: Ada empat petak: $x^2$, $4x$, $2x$, dan $4 \times 2 = 8$. Dua petak yang panjangnya $x$ digabung menjadi $6x$.
meleset: Lihat keempat petaknya: $x^2$, $4x$, $2x$, dan $4 \times 2 = 8$. Petak kanan dan depan sering terlupa. Jumlahnya $x^2 + 6x + 8$.
:::

## Cari polanya | Empat petak, dua yang sejenis

:::alat kebun Kebun yang diperlebar
Atur tambahannya, lalu dekatkan petak yang sejenis.
misi: empat | Buat kebun $(x + 3)(x + 2)$
misi: kumpul | Gabungkan dua petak yang sejenis
misi: cari | Buat kebun dengan luas $x^2 + 9x + 20$
:::

## Kenapa begitu | Setiap suku bertemu setiap suku

:::svg gambar/tabel-kali.svg
$(2x - 3)(x + 5)$ menghasilkan empat hasil kali. Tandanya ikut dikalikan.
:::

## Rumus dan syaratnya | Empat hasil kali

:::rumus Mengalikan dua kurung
$$(a + b)(c + d) = ac + ad + bc + bd$$

Kalau keduanya diawali $x$, suku tengahnya dari jumlah dan suku akhirnya dari hasil kali:

$$(x + p)(x + q) = x^2 + (p + q)x + pq$$
:::

## Contoh bertahap | Dari sisi kardus sampai tiga suku

:::svg gambar/kardus-sisi.svg
latar: gambar/kardus.webp
Kardus untuk contoh pertama, ukurannya dalam dm.
:::

:::bertahap
### Luas permukaan kardus
Berapa luas permukaan kardus di atas?
1. Setiap sisi punya kembaran di seberangnya, jadi semuanya dikali 2.
2. Atas dan bawah: $2x(x + 4) = 2x^2 + 8x$
3. Depan dan belakang: $6(x + 4) = 6x + 24$. Kedua samping: $6x$.
4. Jumlahnya $2x^2 + 20x + 24$ dm².
### Kurung kedua berisi tiga suku
Jabarkan $(x + 3)(x^2 + x - 2)$.
1. Kalikan dengan $x$: $x^3 + x^2 - 2x$
2. Kalikan dengan 3: $3x^2 + 3x$, lalu angkanya [[-6]].
3. Suku $x^2$ digabung menjadi [[4]]$x^2$.
4. Suku $x$ digabung menjadi $-2x + 3x = x$. Sekarang tulis hasilnya di bukumu.
### Giliranmu
Hasil $(x + 6)(x - 2)$ adalah $x^2$, lalu suku $x$, lalu $-12$. Berapa koefisien $x$?
jawab: 4
keliru: 8 | Suku keduanya $-2$, bukan 2.
keliru: -4 | $6x$ positif dan $2x$ yang dikurangkan.
keliru: 0 | Masih ada dua hasil kali yang memuat $x$.
bahas: Empat hasil kalinya $x^2$, $-2x$, $6x$, dan $-12$. Suku yang sejenis digabung: $-2x + 6x = 4x$.
:::

## Jebakan umum | Jangan hanya dua hasil kali

:::jebakan
### Dua petak tertinggal
salah: $(x + 2)(x + 7) = x^2 + 14$
benar: $(x + 2)(x + 7) = x^2 + 9x + 14$
Untuk $x = 1$: $3 \times 8 = 24$, sedangkan $1 + 14 = 15$.
### Negatif dikali negatif
salah: $(x - 4)(x - 3) = x^2 - 7x - 12$
benar: $(x - 4)(x - 3) = x^2 - 7x + 12$
$-4 \times (-3) = 12$, sedangkan suku tengahnya $-3x - 4x = -7x$.
:::

## Cek | Uji pemahamanmu

:::cek
Hasil dari $(3x - 2)(x + 5)$ adalah …

- [ ] $3x^2 - 10$
- [ ] $3x^2 + 17x - 10$
- [x] $3x^2 + 13x - 10$
- [ ] $3x^2 - 13x - 10$

Petunjuk: Tulis keempat hasil kalinya dulu.
Pembahasan: $3x^2 + 15x - 2x - 10 = 3x^2 + 13x - 10$.
:::

:::cek
Taman persegi bersisi $x$ m diperpanjang 5 m ke kanan, tetapi bagian depannya dipotong 1 m. Luasnya sekarang, dalam m², adalah …

- [ ] $x^2 - 5$
- [ ] $x^2 + 6x - 5$
- [ ] $x^2 + 4x + 5$
- [x] $x^2 + 4x - 5$

Petunjuk: Ukurannya menjadi $x + 5$ dan $x - 1$.
Pembahasan: $(x + 5)(x - 1) = x^2 - x + 5x - 5 = x^2 + 4x - 5$.
:::

:::cek
Hasil $(x + p)(x + q)$ adalah $x^2 + 10x + 21$. Nilai $p$ dan $q$ adalah …

- [x] 3 dan 7
- [ ] 1 dan 21
- [ ] 4 dan 6
- [ ] 10 dan 21

Petunjuk: Jumlahnya 10 dan hasil kalinya 21.
Pembahasan: $3 + 7 = 10$ dan $3 \times 7 = 21$. Pasangan 4 dan 6 jumlahnya 10, tetapi hasil kalinya 24.
:::
