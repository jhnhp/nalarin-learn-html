---
judul: Jumlah dan Hasil Kali Akar
soal: 14
ringkas: Sebutkan dua bilangan, dan persamaannya bisa ditulis dalam lima detik. Rahasianya hanya jumlah dan hasil kali.
pola: matematika
sampul: gambar/topi-sulap.webp
skrip: kuadrat
lama: menyusun-persamaan-kuadrat-baru
---

## Teka-teki | Sulap dua bilangan

![Dua kartu bertuliskan minus 3 dan 5 muncul dari topi pesulap](gambar/topi-sulap.webp)

Penonton memilih $-3$ dan 5. Pesulap langsung menulis $x^2 - 2x - 15 = 0$, dan kedua bilangan itu memang akarnya.

:::tanya
Dari mana datangnya $-2$ dan $-15$?
:::

## Cari polanya | Geser kedua akarnya

:::alat dua-akar Dari akar ke persamaan
Seret titiknya, atau pakai penggeser.
misi: lawan | Buat persamaan tanpa suku $x$, tetapi konstantanya ada
misi: nol | Buat persamaan tanpa konstanta, tetapi suku $x$ ada
misi: target | Buat persamaan $x^2 + x - 12 = 0$
:::

Konstantanya selalu sama dengan hasil kali kedua akar. Koefisien $x$ selalu **lawan** dari jumlahnya.

## Kenapa begitu | Buka kurungnya

$$(x - x_1)(x - x_2) = x^2 - (x_1 + x_2)x + x_1x_2$$

Tanda kurang di depan jumlah akar datang dari kedua kurungnya. Di bagian konstanta, dua tanda kurang dikalikan menjadi tambah.

## Rumus dan syaratnya | Bolak-balik

:::rumus Jumlah dan hasil kali akar
Untuk $ax^2 + bx + c = 0$:

$$x_1 + x_2 = -\frac{b}{a}$$
$$x_1 \times x_2 = \frac{c}{a}$$

Sebaliknya, persamaan yang akarnya $x_1$ dan $x_2$ adalah

$$x^2 - (x_1 + x_2)x + x_1x_2 = 0$$
:::

:::info Catatan buku
Halaman 146 menulis $pq = -\frac{c}{a}$. Tanda minusnya tidak seharusnya ada. Akibatnya, jawaban contoh di halaman 147 juga keliru. Persamaan yang akarnya $\frac{1}{2p}$ dan $\frac{1}{2q}$ seharusnya $x^2 - \frac{2}{21}x - \frac{1}{84} = 0$.
:::

## Contoh bertahap | Tanpa mencari akarnya

:::bertahap
### Menyusun persamaan
Susun persamaan yang akarnya 6 dan $-1$.
1. Jumlahnya 5 dan hasil kalinya $-6$.
2. Balik tanda jumlahnya: $x^2 - 5x - 6 = 0$.
3. Periksa dengan $x = 6$: $36 - 30 - 6 = 0$. Cocok.
### Menghitung bentuk lain
Akar $2x^2 - 8x + 3 = 0$ adalah $p$ dan $q$. Hitung $p^2 + q^2$.
1. $p + q =$ [[4]]
2. $p \times q =$ [[1,5]]
3. Karena $(p + q)^2 = p^2 + 2pq + q^2$, maka $p^2 + q^2 = 16 - 3 =$ [[13]].
### Akar yang ditambah 1
Akar $x^2 - 4x + 1 = 0$ adalah $p$ dan $q$. Berapa hasil kali $(p + 1)(q + 1)$?
jawab: 6
keliru: 2 | Menambah 1 pada kedua akar tidak sama dengan menambah 1 pada hasil kalinya. Buka dulu kurungnya.
keliru: 4 | 4 adalah jumlah akarnya.
bahas: $(p + 1)(q + 1) = pq + (p + q) + 1 = 1 + 4 + 1 = 6$.
:::

## Jebakan umum | Dua yang sering terlewat

:::jebakan
### Tanda jumlah akar
salah: $x^2 - 7x + 10 = 0$, jadi jumlah akarnya $-7$
benar: Jumlah akarnya 7
Akarnya 2 dan 5. Keduanya positif, jadi jumlahnya pasti positif.
### Lupa membagi dengan a
salah: $2x^2 - 8x + 3 = 0$, jadi jumlah akarnya 8
benar: Jumlah akarnya $\frac{8}{2} = 4$
:::

## Cek | Uji pemahamanmu

:::cek
Jumlah dan hasil kali akar $3x^2 + 12x - 6 = 0$ berturut-turut adalah …

- [ ] 4 dan $-2$
- [x] $-4$ dan $-2$
- [ ] $-4$ dan 2
- [ ] $-12$ dan $-6$

Petunjuk: Bagi semua suku dengan 3 dulu.
Pembahasan: Persamaannya menjadi $x^2 + 4x - 2 = 0$. Jumlah akarnya $-4$ dan hasil kalinya $-2$.
:::

:::cek
Persamaan kuadrat yang akarnya $-5$ dan $-2$ adalah …

- [ ] $x^2 - 7x + 10 = 0$
- [ ] $x^2 + 7x - 10 = 0$
- [ ] $x^2 - 3x - 10 = 0$
- [x] $x^2 + 7x + 10 = 0$

Petunjuk: Jumlahnya $-7$. Tandanya dibalik saat ditulis di persamaan.
Pembahasan: Jumlahnya $-7$ dan hasil kalinya 10, jadi $x^2 + 7x + 10 = 0$.
:::

:::cek
Akar $x^2 - 6x + 4 = 0$ adalah $p$ dan $q$. Nilai $\frac1p + \frac1q$ adalah …

- [x] $\frac32$
- [ ] $\frac23$
- [ ] 6
- [ ] 24

Petunjuk: Samakan penyebutnya: $\frac1p + \frac1q = \frac{p + q}{pq}$.
Pembahasan: Jumlahnya 6 dan hasil kalinya 4, jadi nilainya $\frac64 = \frac32$.
:::
