---
judul: Cara Campuran dan Pecahan
soal: 8
ringkas: Eliminasi cepat menemukan huruf pertama, substitusi cepat menemukan huruf kedua. Kenapa tidak dipakai bergantian?
pola: matematika
skrip: spldv
lama: spldv-bentuk-khusus
---
## Teka-teki | Penyebut yang mengganggu

Persamaan ini tidak salah, hanya menyebalkan untuk dihitung:

$$\frac{x}{4} + \frac{y}{6} = 4$$

:::alat penyebut Hapus pecahannya
Kalikan kedua ruas dengan bilangan yang sama. Kapan kedua penyebutnya lenyap?
misi: satu | Hapus satu penyebut saja
misi: kecil | Temukan pengali terkecil yang menghapus keduanya
:::

:::tanya
Kalau sebuah sistem kelihatan rumit, apa yang sebaiknya dikerjakan lebih dulu?
:::

## Cari polanya | Rapikan sebelum menghitung

| Bentuk awal | Dikali | Menjadi |
|---|:--:|---|
| $\frac{x}{4} + \frac{y}{6} = 4$ | 12 | $3x + 2y = 48$ |
| $0,5x + 0,2y = 3$ | 10 | $5x + 2y = 30$ |
| $300x + 500y = 7.000$ | $\frac{1}{100}$ | $3x + 5y = 70$ |

Garisnya tidak berubah. Yang berubah hanya cara menulisnya.

:::tebak pengali
Berapa pengali terkecil yang menghapus pecahan di $\frac{x}{3} - \frac{y}{5} = 2$?
- 8
- * 15
- 30
terbukti: KPK dari 3 dan 5 adalah 15, dan hasilnya $5x - 3y = 30$.
meleset: Yang dicari KPK dari 3 dan 5, yaitu 15. Hasilnya $5x - 3y = 30$. Pengali 30 juga menghapus pecahannya, tetapi bukan yang terkecil.
:::

## Kenapa begitu | Dua cara, masing-masing ada enaknya

Eliminasi dua kali berarti mengalikan empat persamaan. Padahal setelah satu huruf ketemu, huruf kedua tinggal dimasukkan ke persamaan yang paling sederhana.

:::alur Cara campuran
Rapikan: hapus pecahan, desimal, dan nol yang berlebih
**Eliminasi** untuk menemukan huruf pertama
**Substitusi** untuk menemukan huruf kedua
Periksa di persamaan yang belum dipakai
:::

## Contoh bertahap | Sampai pecahan pun beres

:::bertahap
### Eliminasi, lalu substitusi
Selesaikan $5x + 3y = 9$ dan $2x - 4y = 14$.
1. Rapikan persamaan kedua, bagi 2: $x - 2y = 7$.
2. Kalikan dengan 5 supaya koefisien $x$ sama: $5x - 10y = 35$.
3. Kurangkan dari persamaan pertama: $13y = -26$, jadi $y = -2$.
4. Masukkan ke $x - 2y = 7$: $x + 4 = 7$, jadi $x = 3$.
5. Periksa di persamaan pertama: $5 \times 3 + 3 \times (-2) = 9$. Benar.
### Dengan pecahan
Selesaikan $\frac{x}{2} + \frac{y}{3} = 5$ dan $x - y = 5$.
1. Kalikan persamaan pertama dengan 6: $3x + 2y =$ [[30]]
2. Kalikan persamaan kedua dengan 2: $2x - 2y =$ [[10]]
3. Jumlahkan: $5x = 40$, jadi $x =$ [[8]]
4. Masukkan ke $x - y = 5$, jadi $y =$ [[3]]
### Dengan desimal
Selesaikan $0,3x + 0,5y = 2,1$ dan $x - 2y = -4$. Berapa nilai $y$?
jawab: 3
keliru: 2 | Itu nilai $x$. Yang ditanyakan $y$.
keliru: 0,3 | Persamaan pertama dikali 10 di semua sukunya, termasuk ruas kanan.
bahas: Dikali 10, persamaan pertama menjadi $3x + 5y = 21$. Persamaan kedua dikali 3 menjadi $3x - 6y = -12$. Kurangkan: $11y = 33$, jadi $y = 3$ dan $x = 2 \times 3 - 4 = 2$.
:::

## Jebakan umum | Saat merapikan

:::jebakan
### Ruas kanan yang tertinggal
salah: $\frac{x}{2} + \frac{y}{3} = 5$ menjadi $3x + 2y = 5$
benar: $3x + 2y = 30$
Bilangan bulat di ruas kanan juga dikali 6.
### Pemeriksaan yang tidak memeriksa
salah: Memeriksa di persamaan yang baru saja dipakai untuk substitusi
benar: Memeriksa di persamaan yang satunya
Persamaan yang dipakai mencari huruf kedua pasti cocok, walaupun huruf pertamanya salah.
:::

## Cek | Uji pemahamanmu

:::cek
Penyelesaian dari $4x + 5y = 7$ dan $3x - 2y = -12$ adalah …
- [ ] $(3, -2)$
- [ ] $(2, -3)$
- [x] $(-2, 3)$
- [ ] $(-3, 2)$
Petunjuk: Hilangkan $y$: kalikan yang pertama dengan 2 dan yang kedua dengan 5.
Pembahasan: $8x + 10y = 14$ dan $15x - 10y = -60$. Jumlahkan: $23x = -46$, jadi $x = -2$. Lalu $5y = 7 + 8 = 15$ dan $y = 3$.
:::

:::cek
Bentuk paling sederhana dari $\frac{x}{6} - \frac{y}{4} = 1$ tanpa pecahan adalah …
- [x] $2x - 3y = 12$
- [ ] $2x - 3y = 1$
- [ ] $3x - 2y = 12$
- [ ] $4x - 6y = 10$
Petunjuk: KPK dari 6 dan 4 adalah 12.
Pembahasan: Dikali 12, $\frac{12x}{6} = 2x$, $\frac{12y}{4} = 3y$, dan ruas kanannya 12. Jadi $2x - 3y = 12$.
:::

:::cek
Rani menyelesaikan $x + 4y = 14$ dan $5x - 2y = 4$. Ia mendapat $y = 3$. Persamaan mana yang paling mudah untuk mencari $x$?
- [ ] $5x - 2y = 4$, karena bilangannya kecil
- [x] $x + 4y = 14$, karena $x$ tidak punya pengali
- [ ] Harus eliminasi sekali lagi
- [ ] Persamaan mana pun memberi hasil yang berbeda
Petunjuk: Di persamaan mana $x$ langsung ketemu tanpa membagi?
Pembahasan: $x = 14 - 4 \times 3 = 2$. Persamaan yang satunya dipakai untuk memeriksa: $5 \times 2 - 2 \times 3 = 4$. Cocok.
:::
