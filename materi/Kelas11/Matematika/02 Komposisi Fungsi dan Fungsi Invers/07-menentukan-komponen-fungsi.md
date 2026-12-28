---
judul: Mencari Fungsi yang Tersembunyi
soal: 8, 9 | 11, 15 | 10
ringkas: Satu dari dua mesinnya ditutup kain. Keluarannya cukup untuk menemukan isinya.
pola: matematika
sampul: gambar/mesin-tertutup.webp
skrip: komposisi
---

## Teka-teki | Di balik kain ungu

![Mesin pertama ditutup kain ungu bertanda tanya, bola dengan tanda tanya berjalan menuju mesin jingga](gambar/mesin-tertutup.webp)

Bola 2 masuk ke mesin yang tertutup, dan bola 11 keluar dari mesin jingga. Mesin jingga mengalikan 2, lalu menambah 1.

:::tebak bola-tengah
Angka berapa yang tertulis di bola ungu?
- 4
- * 5
- 10
terbukti: Dikerjakan mundur, 11 dikurangi 1 menjadi 10, lalu dibagi 2 menjadi 5.
meleset: Kerjakan mundur dari 11: kurangi 1 menjadi 10, lalu bagi 2 menjadi 5. Periksa: $2 \times 5 + 1 = 11$.
:::

## Cari polanya | Tebak isi mesinnya

:::alat tersembunyi Cocokkan tiga percobaan
Geser pengali dan penambahnya sampai ketiga keluarannya sama dengan yang seharusnya.
misi: depan | Temukan rumus $g(x)$, mesin di depan
misi: belakang | Temukan rumus $f(x)$, mesin di belakang
:::

Satu percobaan bisa cocok karena kebetulan. Untuk fungsi linear, dua percobaan sudah cukup, karena dua titik menentukan satu garis.

## Kenapa begitu | Mundur atau ganti nama

Kedua mesin tadi bisa ditemukan tanpa menebak.

:::svg gambar/dua-cara.svg
Mesin ungu belum diketahui. Anak panah hijau menunjukkan hitungan mundurnya.
:::

Kalau $f$ diketahui, anggap $g(x)$ satu bilangan yang dicari:

$$2 \cdot g(x) - 5 = 8x + 1$$

$$g(x) = 4x + 3$$

Kalau $g$ diketahui, keluarannya diberi nama $t = x - 3$, jadi $x = t + 3$:

$$f(t) = 2(t + 3) + 1 = 2t + 7$$

Huruf $t$ hanya nama masukannya. Jadi $f(x) = 2x + 7$.

## Rumus dan syaratnya | Dua cara mencari

:::rumus Fungsi yang belum diketahui
**$f$ diketahui:** masukkan $g(x)$ ke $f$, samakan dengan hasil komposisinya, lalu selesaikan untuk $g(x)$.

**$g$ diketahui:** misalkan keluaran $g$ sebagai $t$, lalu ganti setiap $x$ dengan bentuk $t$.

$$t = g(x)$$
:::

## Contoh bertahap | Satu mesin ditutup

:::bertahap
### Mesin belakang ditutup
Diketahui $g(x) = x + 4$ dan $(f \circ g)(x) = x^2 + 5x - 2$. Tentukan $f(x)$.
1. Misalkan $t = x + 4$, jadi $x = t - 4$.
2. Ganti setiap $x$: $f(t) = (t - 4)^2 + 5(t - 4) - 2$.
3. Buka kurungnya: $f(t) = t^2 - 8t + 16 + 5t - 20 - 2$.
4. Gabungkan, lalu tulis lagi dengan $x$: $f(x) = x^2 - 3x - 6$.
### Mesin depan ditutup
Diketahui $f(x) = 5x + 4$ dan $(f \circ g)(x) = 10x - 6$. Tentukan $g(x)$.
1. Masukkan $g(x)$ ke $f$: $5 \cdot g(x) + 4 = 10x - 6$.
2. Kurangi 4 di kedua ruas: $5 \cdot g(x) = 10x -$ [[10]].
3. Bagi 5: $g(x) = 2x -$ [[2]].
### Langsung ke satu nilai
Diketahui $f(3x - 2) = 6x + 5$. Berapa $f(4)$?
jawab: 17
keliru: 29 | Itu $6 \times 4 + 5$. Yang harus bernilai 4 adalah $3x - 2$, bukan $x$.
keliru: 10 | Angka 10 baru nilai $3x - 2$ saat $x = 4$.
bahas: $3x - 2 = 4$ saat $x = 2$. Jadi $f(4) = 6 \times 2 + 5 = 17$.
:::

## Jebakan umum | Komposisi bukan perkalian

:::jebakan
### Dibagi begitu saja
salah: $g(x)$ dicari dengan membagi $(f \circ g)(x)$ dengan $f(x)$
benar: Selesaikan $f(g(x))$ sebagai persamaan
Komposisi memasukkan $g(x)$ ke $f$. Tidak ada perkalian yang bisa dibatalkan dengan pembagian.
### Hanya hurufnya yang diganti
salah: $t = x - 3$, jadi $x^2 + x$ menjadi $t^2 + t$
benar: $(t + 3)^2 + (t + 3)$
Kalau $t = x - 3$, setiap $x$ bernilai $t + 3$.
:::

## Cek | Uji pemahamanmu

:::cek
Diketahui $f(x) = 3x - 7$ dan $(f \circ g)(x) = 6x - 1$. Rumus $g(x)$ adalah …

- [ ] $18x - 10$
- [ ] $6x + 6$
- [x] $2x + 2$
- [ ] $2x - \frac{8}{3}$

Petunjuk: Tulis $3 \cdot g(x) - 7 = 6x - 1$.
Pembahasan: $3 \cdot g(x) = 6x + 6$, jadi $g(x) = 2x + 2$.
:::

:::cek
Diketahui $g(x) = x - 4$ dan $(f \circ g)(x) = 3x + 1$. Rumus $f(x)$ adalah …

- [x] $3x + 13$
- [ ] $3x - 11$
- [ ] $3x + 5$
- [ ] $3x - 3$

Petunjuk: Kalau $t = x - 4$, berapa $x$?
Pembahasan: $x = t + 4$, jadi $f(t) = 3(t + 4) + 1 = 3t + 13$.
:::

:::cek
Diketahui $f(2x + 3) = 4x^2 + 12x$. Rumus $f(x)$ adalah …

- [ ] $x^2 + 6x$
- [ ] $x^2 + 9$
- [ ] $4x^2 - 9$
- [x] $x^2 - 9$

Petunjuk: Hitung dulu $(2x + 3)^2$, lalu bandingkan dengan $4x^2 + 12x$.
Pembahasan: $(2x + 3)^2 = 4x^2 + 12x + 9$. Jadi $4x^2 + 12x$ adalah kuadrat masukannya dikurangi 9, dan $f(x) = x^2 - 9$.
:::
