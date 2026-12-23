---
judul: Domain, Kodomain, dan Range
soal: 3, 8
ringkas: Kodomain adalah semua hasil yang disediakan. Range hanya yang benar-benar keluar. Keduanya sering dikira sama.
pola: matematika
sampul: gambar/buka-kursi.webp
skrip: fungsi
---
## Teka-teki | Tujuh kursi, berapa yang diduduki?

![Tiga anak berdiri di samping tujuh kursi yang berjajar](gambar/buka-kursi.webp)

Sebuah aturan mengubah setiap bilangan menjadi kuadratnya. Di seberang sudah tersedia tujuh bilangan sebagai calon hasil.

:::tebak kursi
Kalau tiga bilangan masuk, apakah hasilnya selalu tiga bilangan berbeda?
- Ya, selalu tiga
- * Tidak, bisa kurang dari tiga
terbukti: Misalnya $-2$ dan $2$ sama-sama menghasilkan 4.
meleset: Coba masukkan $-2$ dan $2$ di alat. Keduanya menghasilkan 4.
:::

## Cari polanya | Nyalakan hasilnya

:::alat saring Masukkan bilangan, lihat yang menyala
Tekan bilangan di kiri untuk memasukkan atau mengeluarkannya. Aturannya: dikuadratkan.
misi: sembilan | Buat range tepat {0, 4, 9}
misi: hemat | Pakai 4 anggota domain, tetapi range-nya hanya {1, 4}
:::

## Kenapa begitu | Tiga nama untuk tiga peran

:::svg gambar/domain-range.svg
Hanya bilangan yang terkena panah yang masuk range.
:::

Bilangan yang boleh masuk disebut **domain** atau daerah asal. Semua calon hasil disebut **kodomain** atau daerah kawan. Hasil yang benar-benar keluar disebut **range** atau daerah hasil.

## Rumus dan syaratnya | Range ada di dalam kodomain

:::definisi Tiga himpunan pada fungsi $f$ dari $A$ ke $B$
- **Domain:** semua anggota $A$.
- **Kodomain:** semua anggota $B$, terpakai atau tidak.
- **Range:** anggota $B$ yang punya pasangan di $A$.
:::

Kalau fungsinya ditulis sebagai pasangan berurutan, semua angka pertama adalah domain, dan semua angka kedua adalah range. Kodomainnya tidak kelihatan dari situ. Kodomain harus disebutkan di soal.

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Dari pasangan berurutan
Fungsi $\{(2, 7), (4, 9), (6, 7)\}$ memetakan ke $B = \{7, 8, 9\}$. Tentukan domain, kodomain, dan range-nya.
1. Domain dari angka pertama: $\{2, 4, 6\}$.
2. Kodomain disebut di soal: $\{7, 8, 9\}$.
3. Range dari angka kedua: 7, 9, 7. Yang sama cukup ditulis sekali: $\{7, 9\}$.
### Dari rumus
Fungsi $f(x) = 3x - 4$ punya domain $\{0, 1, 2\}$. Lengkapi range-nya.
1. $x = 0$ menghasilkan $3 \times 0 - 4 =$ [[-4]]
2. $x = 1$ menghasilkan $3 \times 1 - 4 =$ [[-1]]
3. $x = 2$ menghasilkan $3 \times 2 - 4 =$ [[2]]
### Banyak anggota range
Fungsi $f(x) = x^2 + 1$ punya domain $\{-2, -1, 0, 1, 2\}$. Berapa banyak anggota range-nya?
jawab: 3
satuan: anggota
keliru: 5 | Itu banyak anggota domainnya. Hitung hasilnya satu per satu, lalu buang yang kembar.
keliru: 2 | Jangan lupa hasil dari 0, yaitu 1.
bahas: Hasilnya 5, 2, 1, 2, 5. Tanpa yang kembar, range-nya $\{1, 2, 5\}$, jadi ada 3 anggota.
:::

## Jebakan umum | Range bukan kodomain

:::jebakan
### Semua kodomain dianggap range
salah: Range fungsi tadi $\{7, 8, 9\}$
benar: Range fungsi tadi $\{7, 9\}$
Bilangan 8 tersedia di kodomain, tetapi tidak pernah menjadi hasil.
### Hasil kembar ditulis dua kali
salah: Range $\{7, 9, 7\}$
benar: Range $\{7, 9\}$
Dalam himpunan, anggota yang sama ditulis sekali.
:::

## Cek | Uji pemahamanmu

:::cek
Fungsi $\{(1, 6), (3, 6), (5, 8)\}$ mempunyai range …

- [ ] $\{1, 3, 5\}$
- [ ] $\{1, 3, 5, 6, 8\}$
- [ ] $\{6, 7, 8\}$
- [x] $\{6, 8\}$

Petunjuk: Range diambil dari bilangan kedua setiap pasangan.
Pembahasan: Bilangan keduanya 6, 6, dan 8, jadi range-nya $\{6, 8\}$. $\{1, 3, 5\}$ adalah domainnya.
:::

:::cek
Fungsi $f(x) = 6 - x$ punya domain $\{1, 2, 4, 8\}$. Range-nya …

- [x] $\{-2, 2, 4, 5\}$
- [ ] $\{2, 4, 5\}$
- [ ] $\{7, 8, 10, 14\}$
- [ ] $\{1, 2, 4, 8\}$

Petunjuk: Hitung $6 - x$ untuk setiap anggota domain, termasuk 8.
Pembahasan: $6 - 1 = 5$, $6 - 2 = 4$, $6 - 4 = 2$, dan $6 - 8 = -2$. Pilihan ketiga muncul kalau 6 malah ditambah $x$.
:::

:::cek
Fungsi $f(x) = x^2$ punya domain $\{-3, -1, 0, 1, 3\}$. Banyak anggota range-nya …

- [ ] $5$
- [x] $3$
- [ ] $2$
- [ ] $4$

Petunjuk: Hitung setiap hasilnya, lalu tulis yang sama satu kali saja.
Pembahasan: Hasilnya 9, 1, 0, 1, 9. Range-nya $\{0, 1, 9\}$, jadi ada 3 anggota.
:::
