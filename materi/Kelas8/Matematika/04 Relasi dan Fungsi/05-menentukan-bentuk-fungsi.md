---
judul: Menemukan Rumus Fungsi Linear
soal: 4, 9, 15
ringkas: Mesinnya tertutup. Kamu hanya boleh memasukkan bilangan dan melihat hasilnya. Berapa percobaan yang kamu perlukan untuk menebak rumusnya?
pola: matematika
sampul: gambar/buka-kotak-rahasia.webp
skrip: fungsi
---
## Teka-teki | Bongkar mesin tanpa membukanya

![Kotak terkunci bertanda tanya dengan kartu 1 menjadi 7 dan kartu 4 yang belum terisi](gambar/buka-kotak-rahasia.webp)

Baru satu percobaan yang tercatat: 1 masuk, 7 keluar.

:::tebak percobaan
Rumus mesinnya berbentuk $f(x) = ax + b$. Berapa percobaan paling sedikit supaya rumusnya pasti?
- 1
- * 2
- 5
- 10
terbukti: Ada dua bilangan yang dicari, $a$ dan $b$, jadi perlu dua catatan.
meleset: Satu catatan cocok dengan banyak rumus. Dua catatan dengan masukan berbeda sudah menentukan $a$ dan $b$.
:::

## Cari polanya | Masukkan, catat, tebak

:::alat tebak-rumus Mesin rahasia
Masukkan beberapa bilangan, geser tebakan $a$ dan $b$, lalu tekan "Cek rumusku".
misi: satu | Pecahkan Mesin 1
misi: dua | Pecahkan Mesin 2, hasilnya turun saat masukannya naik
misi: tiga | Pecahkan Mesin 3
:::

## Kenapa begitu | Dua petunjuk dari catatan

Memasukkan 0 langsung memberi $b$, karena $a \times 0 = 0$. Setelah itu masukkan 1. Selisih kedua hasilnya adalah $a$, sebab setiap $x$ naik 1, hasilnya berubah sebesar $a$.

Kalau masukannya tidak berurutan, perubahan hasilnya dibagi rata dengan perubahan $x$.

## Rumus dan syaratnya | Cari $a$, lalu $b$

:::rumus Fungsi $f(x) = ax + b$ dari dua nilainya
$$a = \frac{f(q) - f(p)}{q - p}$$

$$b = f(p) - a \times p$$

$p$ dan $q$ dua masukan yang berbeda.
:::

Urutannya harus sama di atas dan di bawah. Kalau di atas $f(q)$ ditulis dulu, di bawah $q$ juga ditulis dulu.

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Hasilnya naik
Fungsi $f(x) = ax + b$ punya $f(2) = 1$ dan $f(6) = 9$. Tentukan rumusnya.
1. Hasil berubah $9 - 1 = 8$ saat $x$ berubah $6 - 2 = 4$.
2. $a = 8 : 4 = 2$.
3. Masukkan $f(2) = 1$: $2 \times 2 + b = 1$, jadi $b = -3$.
4. Rumusnya $f(x) = 2x - 3$. Periksa: $f(6) = 12 - 3 = 9$.
### Hasilnya turun
Fungsi $f(x) = ax + b$ punya $f(1) = 9$ dan $f(4) = 3$. Lengkapi langkahnya.
1. Hasil berubah $3 - 9 =$ [[-6]] saat $x$ berubah $4 - 1 = 3$.
2. $a = -6 : 3 =$ [[-2]]
3. Dari $f(1) = 9$: $-2 + b = 9$, jadi $b =$ [[11]]
### Giliranmu
Fungsi $f(x) = ax + b$ punya $f(-1) = 1$ dan $f(3) = 13$. Hitung $f(10)$.
jawab: 34
keliru: 30 | Itu baru $a \times 10$. Tambahkan $b$.
keliru: 64 | Jarak dari $-1$ ke 3 adalah 4, bukan 2.
keliru: 26 | Periksa tanda $b$: $a \times (-1) + b = 1$.
bahas: $a = \frac{13 - 1}{3 - (-1)} = \frac{12}{4} = 3$. Dari $f(-1) = 1$, $-3 + b = 1$ sehingga $b = 4$. Jadi $f(10) = 30 + 4 = 34$.
:::

## Jebakan umum | Selisih $x$ terlupakan

:::jebakan
### Selisih hasil langsung dijadikan $a$
salah: $f(2) = 1$ dan $f(6) = 9$, jadi $a = 8$
benar: $f(2) = 1$ dan $f(6) = 9$, jadi $a = 8 : 4 = 2$
Perubahan 8 itu terjadi selama $x$ naik 4 langkah.
### Hanya memeriksa satu catatan
salah: $f(x) = x + 3$ cocok karena $f(1) = 4$, padahal $f(2) = 8$
benar: $f(x) = 4x$ cocok untuk $f(1) = 4$ dan $f(2) = 8$
Rumus harus cocok dengan semua catatan.
:::

## Cek | Uji pemahamanmu

:::cek
Rumus yang sesuai untuk $\{(0, 4), (1, 9), (2, 14)\}$ adalah …

- [ ] $f(x) = 4x + 5$
- [x] $f(x) = 5x + 4$
- [ ] $f(x) = 9x$
- [ ] $f(x) = x + 4$

Petunjuk: $f(0)$ langsung memberi $b$.
Pembahasan: $f(0) = 4$, jadi $b = 4$. Setiap $x$ naik 1, hasilnya naik 5, jadi $a = 5$. Pilihan $f(x) = 4x + 5$ menukar $a$ dan $b$.
:::

:::cek
Fungsi $f(x) = ax + b$ punya $f(2) = 8$ dan $f(6) = -4$. Nilai $f(4)$ adalah …

- [ ] $-3$
- [ ] $26$
- [ ] $4$
- [x] $2$

Petunjuk: $a = \frac{-4 - 8}{6 - 2}$.
Pembahasan: $a = \frac{-12}{4} = -3$. Dari $f(2) = 8$, $-6 + b = 8$ sehingga $b = 14$. Jadi $f(4) = -12 + 14 = 2$. Hasil 26 muncul kalau tanda $a$ terbalik.
:::

:::cek
Fungsi $f(x) = ax + b$ punya $f(0) = -3$ dan $f(4) = 5$. Rumusnya …

- [x] $f(x) = 2x - 3$
- [ ] $f(x) = 2x + 3$
- [ ] $f(x) = 5x - 3$
- [ ] $f(x) = x + 1$

Petunjuk: Nilai $f(0)$ langsung memberi $b$.
Pembahasan: $b = -3$. Dari $4a - 3 = 5$, $a = 2$. Rumus $x + 1$ cocok untuk $f(4)$, tetapi tidak untuk $f(0)$.
:::
