---
judul: Membalik Fungsi
soal: 3, 11, 15 | 6, 12, 14 | 6, 12, 15
ringkas: Dari jarak ke ongkos sudah biasa. Fungsi invers menghitung arah sebaliknya, dari ongkos ke jarak.
pola: matematika
sampul: gambar/taksi.webp
skrip: komposisi
---

## Teka-teki | Dari ongkos ke jarak

![Taksi kuning di jalan kota, di sampingnya rambu hijau bertuliskan 8 km](gambar/taksi.webp)

Ongkos taksi ini Rp8.000 di awal, ditambah Rp5.000 per km. Untuk 8 km, ongkosnya Rp48.000.

:::tebak uang-taksi
Uangmu Rp33.000. Sejauh apa kamu bisa naik taksi itu?
- * 5 km
- 6,6 km
- 8,2 km
terbukti: Rp33.000 dikurangi Rp8.000 menjadi Rp25.000, lalu dibagi Rp5.000 menjadi 5 km.
meleset: Kurangi dulu ongkos awalnya: sisanya Rp25.000. Dibagi Rp5.000, hasilnya 5 km.
:::

## Cari polanya | Kembalikan ke asalnya

:::alat pembalik Susun mesin pembaliknya
Pilih dua mesin untuk baris bawah, sampai setiap masukan kembali ke angka asalnya.
misi: satu | Balikkan $5x + 2$
misi: dua | Balikkan $(x - 4) : 3$
misi: tiga | Balikkan $x^3 - 1$
:::

Setiap operasi diganti lawannya, dan yang dikerjakan terakhir dibalik lebih dulu.

## Kenapa begitu | Dua arah

Fungsi $f$ membawa $x$ ke $y$. Fungsi inversnya, $f^{-1}$, membawa $y$ kembali ke $x$.

:::svg gambar/bolak-balik.svg
Domain dan range bertukar tempat.
:::

## Rumus dan syaratnya | Tiga langkah

:::rumus Mencari rumus invers
1. Tulis $y = f(x)$.
2. Selesaikan sampai $x$ sendirian di satu ruas.
3. Tukar namanya: $x$ menjadi $f^{-1}(x)$, dan $y$ menjadi $x$.

Untuk memeriksa, gabungkan keduanya. Hasilnya harus kembali ke $x$:

$$f(f^{-1}(x)) = x$$
$$f^{-1}(f(x)) = x$$
:::

Buku halaman 121 menukar $x$ dan $y$ di awal, baru menyelesaikannya. Hasilnya sama.

Tidak semua rumus bisa dibalik. Fungsi $f(x) = \frac{6x + 3}{2x + 1}$ selalu bernilai 3, karena pembilangnya 3 kali penyebutnya. Masukannya tidak bisa dilacak lagi.

## Contoh bertahap | Dari pecahan sampai satu angka

:::bertahap
### Fungsi pecahan
Diketahui $f(x) = \frac{3x + 2}{x - 4}$ dengan $x \neq 4$. Tentukan $f^{-1}(x)$.
1. Kalikan silang: $y(x - 4) = 3x + 2$, jadi $xy - 4y = 3x + 2$.
2. Kumpulkan suku yang memuat $x$: $xy - 3x = 4y + 2$.
3. Keluarkan $x$: $x(y - 3) = 4y + 2$, jadi $x = \frac{4y + 2}{y - 3}$.
4. Tukar namanya: $f^{-1}(x) = \frac{4x + 2}{x - 3}$ dengan $x \neq 3$.
### Fungsi linear
Diketahui $f(x) = 4x + 10$. Tentukan $f^{-1}(x)$, lalu periksa.
1. Tulis $y = 4x + 10$, jadi $4x = y -$ [[10]].
2. Bagi dengan [[4]], lalu tukar namanya: $f^{-1}(x) = \frac{x - 10}{4}$.
3. Periksa: $f(1) = 14$, dan $f^{-1}(14) =$ [[1]].
### Masukannya bukan x
Diketahui $f(x - 3) = 5x + 2$. Berapa $f^{-1}(22)$?
jawab: 1
keliru: 4 | Itu baru nilai $x$. Masukan $f$ di sini adalah $x - 3$.
keliru: 112 | Angka 22 adalah keluaran $f$, jadi jangan dimasukkan sebagai $x$.
bahas: $5x + 2 = 22$ saat $x = 4$, dan masukan $f$ saat itu $4 - 3 = 1$. Jadi $f(1) = 22$. Rumusnya $f(x) = 5(x + 3) + 2 = 5x + 17$, dan $f^{-1}(x) = \frac{x - 17}{5}$.
:::

## Jebakan umum | Lambang dan urutan

:::jebakan
### Dikira pangkat
salah: $f(x) = 2x$, jadi $f^{-1}(x) = \frac{1}{2x}$
benar: $f^{-1}(x) = \frac{x}{2}$
Tanda $-1$ di sini bukan pangkat. Artinya fungsi yang membalik $f$.
### Urutannya tidak dibalik
salah: $f(x) = 5x + 2$, jadi $f^{-1}(x) = \frac{x}{5} - 2$
benar: $f^{-1}(x) = \frac{x - 2}{5}$
Coba $f(1) = 7$. Rumus yang benar mengembalikan 7 menjadi 1.
:::

## Cek | Uji pemahamanmu

:::cek
Invers dari $f(x) = 8 - 2x$ adalah …

- [ ] $f^{-1}(x) = \frac{x - 8}{2}$
- [ ] $f^{-1}(x) = \frac{1}{8 - 2x}$
- [x] $f^{-1}(x) = \frac{8 - x}{2}$
- [ ] $f^{-1}(x) = 8 + 2x$

Petunjuk: Dari $y = 8 - 2x$, pindahkan $2x$ ke kiri dan $y$ ke kanan.
Pembahasan: $2x = 8 - y$, jadi $x = \frac{8 - y}{2}$. Periksa: $f(1) = 6$, dan $\frac{8 - 6}{2} = 1$.
:::

:::cek
Diketahui $f(x) = \frac{x + 5}{3}$. Nilai $f^{-1}(4)$ adalah …

- [ ] 3
- [ ] 17
- [ ] $\frac{1}{3}$
- [x] 7

Petunjuk: Masukan apa yang membuat $f(x) = 4$?
Pembahasan: $\frac{x + 5}{3} = 4$, jadi $x + 5 = 12$ dan $x = 7$.
:::

:::cek
Fungsi $f$ punya domain $1 \leq x \leq 6$ dan range $10 \leq y \leq 40$. Domain $f^{-1}$ adalah …

- [ ] $1 \leq x \leq 6$
- [x] $10 \leq x \leq 40$
- [ ] $-6 \leq x \leq -1$
- [ ] semua bilangan real

Petunjuk: Masukan $f^{-1}$ adalah keluaran $f$.
Pembahasan: Domain dan range bertukar tempat, jadi domain $f^{-1}$ sama dengan range $f$.
:::
