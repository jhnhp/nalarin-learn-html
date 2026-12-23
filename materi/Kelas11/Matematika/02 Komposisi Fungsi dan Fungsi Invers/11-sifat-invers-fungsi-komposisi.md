---
judul: Membalik Dua Proses
soal: 12 | 5, 20 | 13, 14, 16
ringkas: Yang dipakai terakhir dilepas lebih dulu. Mesin sandi terkenal bekerja dengan aturan yang sama.
pola: matematika
sampul: gambar/sepatu.webp
skrip: komposisi
---

## Teka-teki | Kaus kaki dan sepatu

![Sepasang kaus kaki putih bergaris biru dan sepasang sepatu merah di atas alas hijau](gambar/sepatu.webp)

Kaus kaki dipakai dulu, baru sepatu. Melepasnya terbalik: sepatu dulu, baru kaus kaki.

:::tebak dua-langkah
Sebuah angka ditambah 3, lalu dikalikan 4. Hasilnya 28. Bagaimana mendapatkan angka awalnya?
- Kurangi 3, lalu bagi 4
- * Bagi 4, lalu kurangi 3
- Urutannya bebas
terbukti: 28 dibagi 4 menjadi 7, lalu dikurangi 3 menjadi 4. Periksa: $(4 + 3) \times 4 = 28$.
meleset: Perkaliannya dikerjakan terakhir, jadi dibalik lebih dulu: $28 : 4 = 7$, lalu $7 - 3 = 4$.
:::

## Cari polanya | Jalan pulang

:::alat lepas Urutkan mesin pembaliknya
Baris bawah harus mengembalikan angkanya ke masukan semula.
misi: pulang | Tukar mesin pembaliknya sampai angkanya kembali
:::

## Kenapa begitu | Mundur dari ujung

:::svg gambar/dua-proses.svg
Angka di ujung kanan keluar dari $f$. Hanya $f^{-1}$ yang bisa mengembalikannya ke $g(x)$.
:::

## Rumus dan syaratnya | Urutannya terbalik

:::rumus Invers fungsi komposisi
$$(f \circ g)^{-1} = g^{-1} \circ f^{-1}$$

Syaratnya, $f$ dan $g$ sama-sama punya invers.
:::

Mesin sandi memakai jalan pulang ini. Huruf melewati cakram $g$, dipantulkan $r$, lalu melewati cakram yang sama dari arah sebaliknya:

$$e = g^{-1} \circ r \circ g$$

:::alat sandi Mesin sandi delapan huruf
Model kecil buatan sendiri, dengan satu cakram. Ketik satu huruf, lalu ketik hasilnya.
misi: balik | Ketik satu huruf, lalu ketik hasilnya. Huruf apa yang keluar?
misi: putar | Ulangi di posisi cakram yang lain
misi: pesan | Di posisi 3, baca pesan DHAGE
:::

Pemantulnya menukar huruf dua-dua, jadi $r^{-1} = r$. Karena itu $e^{-1} = e$: mesin yang menulis sandi juga bisa membacanya.

:::cerita
### 1932 · Warsawa
gambar: gambar/mesin-sandi.webp Mesin mirip mesin ketik di meja kayu, satu lampu hurufnya menyala, di sampingnya kertas berisi sandi
Marian Rejewski mulai bekerja di Biro Sandi Polandia bersama dua matematikawan muda, Jerzy Różycki dan Henryk Zygalski. Sasarannya Enigma, mesin sandi Jerman.
### 1933 · Huruf yang ditukar
gambar: gambar/cakram-sandi.webp Tiga cakram berhuruf pada satu poros, dengan jarum-jarum kontak di sisinya
Setiap cakram menukar 26 huruf, jadi bisa ditulis sebagai fungsi bijektif. Dengan teori itu, sandinya terpecahkan. Pada Juli 1939 caranya dibagikan kepada Inggris dan Prancis.
### Sumber
Sumber: [MacTutor, Universitas St Andrews](https://mathshistory.st-andrews.ac.uk/Biographies/Rejewski/), dan [American Mathematical Society](https://www.ams.org/samplings/feature-column/fcarc-enigma).
:::

## Contoh bertahap | Satu per satu

:::bertahap
### Balik masing-masing
Diketahui $f(x) = 5x - 1$ dan $g(x) = x + 6$. Tentukan $(f \circ g)^{-1}(x)$.
1. Balik satu per satu: $f^{-1}(x) = \frac{x + 1}{5}$ dan $g^{-1}(x) = x - 6$.
2. Kerjakan $f^{-1}$ dulu, lalu $g^{-1}$: $\frac{x + 1}{5} - 6$.
3. Sederhanakan: $(f \circ g)^{-1}(x) = \frac{x - 29}{5}$.
4. Periksa lewat jalan lain: $(f \circ g)(x) = 5x + 29$, dan inversnya sama.
### Dengan angka
Diketahui $f(x) = x^3$ dan $g(x) = 4x - 5$. Hitung $(f \circ g)^{-1}(27)$.
1. $f^{-1}$ dulu: akar pangkat tiga dari 27 adalah [[3]].
2. Lalu $g^{-1}$: $4x - 5 = 3$, jadi $x =$ [[2]].
3. Periksa: $g(2) = 3$, dan $f(3) =$ [[27]].
### Inversnya sudah diketahui
Diketahui $f^{-1}(x) = x - 8$ dan $g^{-1}(x) = \frac{x}{2}$. Berapa $(f \circ g)^{-1}(20)$?
jawab: 6
keliru: 2 | Itu $g^{-1}$ dulu. Di $f \circ g$, yang dikerjakan terakhir adalah $f$.
keliru: 12 | Itu baru $f^{-1}(20)$. Lanjutkan dengan $g^{-1}$.
bahas: $f^{-1}(20) = 12$, lalu $g^{-1}(12) = 6$.
:::

## Jebakan umum | Urutannya tetap

:::jebakan
### Tandanya dibagikan begitu saja
salah: Invers $f \circ g$ adalah $f^{-1} \circ g^{-1}$
benar: Inversnya $g^{-1} \circ f^{-1}$
Seperti melepas kaus kaki sebelum sepatu: langkah pertamanya sudah buntu.
:::

## Cek | Uji pemahamanmu

:::cek
Diketahui $f(x) = 3x$ dan $g(x) = x - 7$. Rumus $(f \circ g)^{-1}(x)$ adalah …

- [ ] $\frac{x}{3} - 7$
- [ ] $\frac{x + 7}{3}$
- [ ] $3x + 21$
- [x] $\frac{x}{3} + 7$

Petunjuk: Balik $f$ dulu, lalu balik $g$.
Pembahasan: $f^{-1}(x) = \frac{x}{3}$ dan $g^{-1}(x) = x + 7$, jadi hasilnya $\frac{x}{3} + 7$.
:::

:::cek
Diketahui $f^{-1}(10) = 4$ dan $g^{-1}(4) = -1$. Nilai $(f \circ g)(-1)$ adalah …

- [ ] $-1$
- [x] 10
- [ ] 4
- [ ] 40

Petunjuk: $g^{-1}(4) = -1$ berarti $g(-1) = 4$.
Pembahasan: $g(-1) = 4$ dan $f(4) = 10$, jadi $(f \circ g)(-1) = 10$.
:::

:::cek
Tiga proses dikerjakan berurutan: $h$, lalu $g$, lalu $f$. Urutan membaliknya adalah …

- [x] $f^{-1}$, lalu $g^{-1}$, lalu $h^{-1}$
- [ ] $h^{-1}$, lalu $g^{-1}$, lalu $f^{-1}$
- [ ] $f^{-1}$, lalu $h^{-1}$, lalu $g^{-1}$
- [ ] $g^{-1}$, lalu $f^{-1}$, lalu $h^{-1}$

Petunjuk: Mulai dari proses yang paling akhir.
Pembahasan: Yang terakhir dikerjakan adalah $f$, jadi $f^{-1}$ lebih dulu, dan $h^{-1}$ paling akhir.
:::
