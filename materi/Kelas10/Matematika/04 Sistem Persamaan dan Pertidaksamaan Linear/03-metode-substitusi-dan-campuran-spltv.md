---
judul: Substitusi dan Campuran
soal: 1
ringkas: Kadang satu huruf sudah diceritakan oleh huruf lain. Mulai dari sana, dan hitungannya menjadi pendek.
pola: matematika
sampul: gambar/menara.webp
skrip: sistem-linear
---

## Teka-teki | Tiga menara dari 22 balok

![Tiga menara balok berwarna merah, biru, dan kuning dengan tinggi berbeda](gambar/menara.webp)

Menara biru dua balok lebih tinggi daripada merah. Menara kuning dua kali setinggi merah. Seluruhnya terpakai 22 balok.

:::tebak merah
Tanpa menghitung satu per satu di gambar, kamu mulai dari menara mana?
- * Merah, karena dua menara lain diceritakan dari merah
- Biru, karena di tengah
- Kuning, karena paling tinggi
terbukti: Biru dan kuning bisa diganti dengan bentuk yang memuat merah saja.
meleset: Merah. Biru dan kuning sama-sama diceritakan dari merah, jadi keduanya bisa diganti.
:::

## Cari polanya | Satu menara mengatur semuanya

:::alat menara Ubah menara merah
misi: duadua | Pakai tepat 22 balok
misi: tigapuluh | Pakai tepat 30 balok
:::

Tiga huruf menyusut menjadi satu: $a + (a + 2) + 2a = 4a + 2$.

## Kenapa begitu | Yang sama boleh saling mengganti

Kalau $b = a + 2$, setiap $b$ boleh diganti $a + 2$ tanpa mengubah kebenaran persamaannya. Mengganti seperti ini disebut **substitusi**.

## Rumus dan syaratnya | Kapan memakai yang mana

| Ciri sistemnya | Cara yang pendek |
|---|---|
| Ada huruf yang sendirian, misalnya $y = 2x - 1$ | Substitusi |
| Ada persamaan yang hanya memuat dua huruf | Substitusi, mulai dari yang pendek |
| Sebagian ruas kiri muncul di persamaan lain | Kurangkan langsung |
| Semua memuat tiga huruf dengan koefisien besar | Eliminasi |

Mencampur keduanya boleh. Eliminasi untuk mengurangi huruf, lalu substitusi untuk menyelesaikan sisanya.

:::tips Selalu periksa
Masukkan hasilnya ke persamaan yang **belum** dipakai di langkah terakhir. Salah hitung akan langsung ketahuan.
:::

## Contoh bertahap | Mulai dari yang paling pendek

:::bertahap
### Berantai
Selesaikan $x + y + z = 10$, $y = 2x$, dan $z = y - 5$.
1. Tulis semuanya dengan $x$: $y = 2x$ dan $z = 2x - 5$.
2. Masukkan: $x + 2x + 2x - 5 = 10$, jadi $5x = 15$ dan $x = 3$.
3. $y = 6$ dan $z = 1$. Periksa: $3 + 6 + 1 = 10$.
### Dua huruf dulu
Selesaikan $x + z = 5$ (1), $2x - y + z = 4$ (2), dan $x + 2y + z = 11$ (3).
1. Ruas kiri (3) memuat $x + z$, dan nilainya [[5]].
2. Jadi $2y + 5 = 11$, dan $y =$ [[3]].
3. Masukkan ke (2): $2x + z = 7$. Kurangi dengan (1): $x =$ [[2]].
4. $z =$ [[3]].
### Coba sendiri
Diketahui $x + y + z = 17$, $y = x + 3$, dan $z = 2x - 2$. Berapa nilai $z$?
jawab: 6
keliru: 4 | Itu nilai $x$. Masukkan ke $z = 2x - 2$.
keliru: 7 | Itu nilai $y$.
bahas: $x + x + 3 + 2x - 2 = 17$, jadi $4x + 1 = 17$ dan $x = 4$. Maka $z = 2 \times 4 - 2 = 6$.
:::

## Jebakan umum | Kurungnya hilang

:::jebakan
### Tanda minus di depan kurung
salah: $x - y$ dengan $y = 2x - 1$ menjadi $x - 2x - 1$
benar: Hasilnya $x - (2x - 1) = x - 2x + 1$
### Kembali ke persamaan yang sama
salah: Dari (1) didapat $x = 5 - z$, lalu dimasukkan lagi ke (1)
benar: Masukkan ke (2) atau (3)
Kalau dikembalikan ke asalnya, hasilnya hanya $5 = 5$.
:::

## Cek | Uji pemahamanmu

:::cek
Penyelesaian sistem $x + y + z = 12$, $y + z = 7$, dan $x - y = 2$ adalah …

- [ ] $(7, 5, 0)$
- [ ] $(5, 4, 3)$
- [x] $(5, 3, 4)$
- [ ] $(4, 3, 5)$

Petunjuk: Ruas kiri persamaan kedua ada di dalam persamaan pertama.
Pembahasan: $x = 12 - 7 = 5$, lalu $y = 5 - 2 = 3$, dan $z = 7 - 3 = 4$.
:::

:::cek
Langkah pertama yang paling pendek untuk $3x + 2y - z = 4$, $x - 4z = 1$, dan $2x + 5y + 3z = 7$ adalah …

- [x] menulis $x = 1 + 4z$
- [ ] menulis $y = \frac{4 - 3x + z}{2}$
- [ ] menulis $z = \frac{7 - 2x - 5y}{3}$
- [ ] mengalikan persamaan pertama dengan 5

Petunjuk: Cari huruf yang koefisiennya 1 di persamaan terpendek.
Pembahasan: Persamaan kedua hanya memuat dua huruf, dan koefisien $x$-nya 1. Tidak ada pecahan yang muncul.
:::

:::cek
Umur Budi 3 tahun lebih tua daripada Adi, dan umur Citra dua kali umur Adi. Jumlah umur mereka 31 tahun. Umur Citra adalah …

- [ ] 7 tahun
- [ ] 10 tahun
- [ ] 12 tahun
- [x] 14 tahun

Petunjuk: Tulis semuanya dengan umur Adi.
Pembahasan: $a + (a + 3) + 2a = 31$, jadi $4a = 28$ dan $a = 7$. Umur Citra $2 \times 7 = 14$ tahun.
:::
