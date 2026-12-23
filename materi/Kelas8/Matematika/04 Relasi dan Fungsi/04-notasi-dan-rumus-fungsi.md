---
judul: Menghitung Nilai Fungsi
soal: 2, 10, 14
ringkas: Tulisan f(3) bukan f dikali 3. Itu cara singkat untuk berkata: masukkan 3 ke mesin f, lalu lihat apa yang keluar.
pola: matematika
sampul: gambar/buka-mesin-fungsi.webp
---
## Teka-teki | Mesin yang mengerjakan dua langkah

![Mesin ungu dengan corong. Bola bertanda 5 akan masuk, dan bola bertanda 17 sudah keluar](gambar/buka-mesin-fungsi.webp)

:::svg gambar/mesin-hitung.svg
latar: gambar/mesin-fungsi.webp
Mesin ini mengalikan masukannya dengan 3, lalu menambah 2.
:::

:::tebak lima
Bilangan 5 masuk dan 17 keluar. Kalau 0 yang masuk, berapa yang keluar?
- 0
- * 2
- 3
- 5
terbukti: $0 \times 3 = 0$, lalu ditambah 2 menjadi 2.
meleset: Kerjakan kedua langkahnya: $0 \times 3 = 0$, lalu ditambah 2 menjadi 2.
:::

## Cari polanya | Ubah mesinnya

:::sim sim/mesin-fungsi.html 640 Mesin fungsi
Geser masukan $x$ dan perhatikan tabelnya. Lalu ubah pengalinya. Kalau $x$ naik 1, hasilnya berubah berapa?
:::

Setiap $x$ naik 1, hasilnya selalu berubah sebesar pengalinya. Di $x = 0$, yang tersisa hanya penambahnya.

## Kenapa begitu | $x$ adalah tempat kosong

Rumus $f(x) = 3x + 2$ dibaca "$f$ dari $x$ sama dengan $3x + 2$". Huruf $x$ menunggu diisi. Untuk menghitung $f(5)$, ganti **setiap** $x$ dengan 5:

$$f(5) = 3 \times 5 + 2 = 17$$

## Rumus dan syaratnya | Dua arah pertanyaan

:::rumus Nilai fungsi linear
$$f(x) = ax + b$$

- Diketahui $x$, dicari hasilnya: masukkan $x$ ke rumus.
- Diketahui hasilnya, dicari $x$: buat persamaan $ax + b = \text{hasil}$, lalu selesaikan.
:::

Bilangan negatif ditulis di dalam kurung saat dimasukkan, supaya tandanya tidak hilang.

:::contoh Rumus dengan kuadrat
Diketahui $g(x) = x^2 + 2x$. Hitung $g(-3)$.

1. Ganti setiap $x$ dengan $(-3)$: $g(-3) = (-3)^2 + 2 \times (-3)$.
2. Hitung kuadratnya: $(-3)^2 = 9$.
3. Hitung perkaliannya: $2 \times (-3) = -6$.
4. Jumlahkan: $9 + (-6) = 3$.

Jawaban: $g(-3) = 3$
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Masukan negatif
Diketahui $f(x) = 7 - 2x$. Hitung $f(-4)$.
1. Ganti $x$ dengan $(-4)$: $f(-4) = 7 - 2 \times (-4)$.
2. Kalikan dulu: $2 \times (-4) = -8$.
3. Mengurangi $-8$ sama dengan menambah 8: $7 - (-8) = 15$.
### Mencari masukannya
Diketahui $f(x) = 5x - 3$ dan $f(k) = 22$. Lengkapi langkahnya.
1. Tulis persamaannya: $5k - 3 = 22$.
2. Tambah 3 di kedua sisi: $5k =$ [[25]]
3. Bagi dengan 5: $k =$ [[5]]
### Giliranmu
Diketahui $h(x) = 4x + 9$. Untuk $x$ berapa $h(x) = 1$?
jawab: -2
keliru: 13 | Itu $h(1)$. Di sini 1 adalah hasilnya, bukan masukannya.
keliru: 2 | Periksa tandanya: $4x = 1 - 9$.
keliru: 2,5 | 9 dikurangkan dari 1, bukan ditambahkan.
bahas: $4x + 9 = 1$, jadi $4x = -8$ dan $x = -2$. Periksa: $4 \times (-2) + 9 = 1$.
:::

## Jebakan umum | Tanda kurung dan arah

:::jebakan
### $f(3)$ dianggap perkalian
salah: $f(3)$ berarti $f$ dikali 3
benar: $f(3)$ adalah hasil saat 3 dimasukkan
Tanda kurungnya hanya tempat menaruh masukan.
### Masukan tertukar dengan hasil
salah: $f(k) = 22$ berarti $k = 22$
benar: $f(k) = 22$ berarti hasilnya 22
Yang di dalam kurung masukan, yang di kanan tanda sama dengan hasilnya.
### Kuadrat bilangan negatif
salah: $(-3)^2 = -9$
benar: $(-3)^2 = 9$
Kurungnya ikut dikuadratkan, jadi hasilnya positif.
:::

## Cek | Uji pemahamanmu

:::cek
Diketahui $f(x) = 8 - 5x$. Nilai $f(-1)$ adalah …

- [ ] $3$
- [ ] $-3$
- [x] $13$
- [ ] $-13$

Petunjuk: Tulis $8 - 5 \times (-1)$, lalu kalikan dulu.
Pembahasan: $5 \times (-1) = -5$, dan $8 - (-5) = 13$. Hasil 3 muncul kalau tanda minus pada $-1$ terlewat.
:::

:::cek
Diketahui $g(x) = 6x + 5$. Jika $g(m) = 29$, nilai $m$ adalah …

- [x] $4$
- [ ] $24$
- [ ] $179$
- [ ] $\frac{17}{3}$

Petunjuk: 29 adalah hasil. Buat persamaan $6m + 5 = 29$.
Pembahasan: $6m = 24$, jadi $m = 4$. Nilai 179 muncul kalau 29 dimasukkan ke rumus, dan $\frac{17}{3}$ kalau 5 ditambahkan ke 29.
:::

:::cek
Diketahui $f(x) = 2x + 7$. Nilai $f(a + 1)$ adalah …

- [ ] $2a + 8$
- [ ] $2a + 7$
- [ ] $3a + 7$
- [x] $2a + 9$

Petunjuk: Ganti setiap $x$ dengan $(a + 1)$, termasuk kurungnya.
Pembahasan: $2(a + 1) + 7 = 2a + 2 + 7 = 2a + 9$. Hasil $2a + 8$ muncul kalau 1 tidak ikut dikalikan 2.
:::
