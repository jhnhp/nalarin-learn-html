---
judul: Satu, Nol, atau Tak Hingga
soal: 4, 15
ringkas: Dua petunjuk biasanya cukup untuk satu jawaban. Kadang petunjuknya bertentangan, kadang yang kedua tidak menambah apa-apa.
pola: matematika
skrip: spldv
---
## Teka-teki | Kasir ini pasti salah

Pembeli pertama membayar Rp18.000 untuk 1 mangga dan 2 apel. Pembeli kedua membeli 2 mangga dan 4 apel di toko yang sama, lalu membayar Rp40.000.

:::tebak kasir
Berapa harga sebuah mangga?
- Rp4.000
- Rp10.000
- * Tidak ada harga yang cocok
terbukti: Belanja kedua tepat dua kali belanja pertama, jadi seharusnya Rp36.000. Kedua struk itu bertentangan.
meleset: Belanja kedua tepat dua kali belanja pertama, jadi seharusnya Rp36.000, bukan Rp40.000. Tidak ada harga yang bisa membuat kedua struk itu benar.
:::

:::tanya
Bagaimana mengenali sistem yang tidak punya jawaban, sebelum lelah menghitungnya?
:::

## Cari polanya | Ubah garis yang kedua

Garis biru tetap. Ubah bilangan di garis jingga, lalu perhatikan titik potongnya.

:::alat dua-garis Dua garis, tiga keadaan
Tombolnya mengubah koefisien $x$, koefisien $y$, dan ruas kanan persamaan kedua.
misi: titik | Buat kedua garis berpotongan di (2, 2)
misi: sejajar | Buat keduanya sejajar
misi: berimpit | Buat keduanya berimpit, tetapi angkanya tidak sama persis
:::

## Kenapa begitu | Bandingkan pengalinya

:::sisi
### Berpotongan
gambar: gambar/berpotongan.svg
Kemiringannya berbeda, jadi garisnya bertemu **satu kali**. Contohnya $x + y = 4$ dan $x - y = 2$, dengan titik potong $(3, 1)$.
### Sejajar
gambar: gambar/sejajar.svg
Kemiringannya sama, letaknya berbeda. Keduanya **tidak pernah bertemu**. Contohnya $x + y = 4$ dan $2x + 2y = 4$.
### Berimpit
gambar: gambar/berimpit.svg
Persamaan kedua hanya kelipatan yang pertama. Contohnya $x + y = 4$ dan $2x + 2y = 8$. **Semua** titik di garis itu adalah penyelesaian.
:::

Untuk $x + y = 4$ dan $2x + 2y = 4$, ruas kirinya dikali 2 tetapi ruas kanannya tidak. Itulah pertentangan seperti di dua struk tadi.

## Rumus dan syaratnya | Tiga perbandingan

:::rumus Banyak penyelesaian SPLDV
$$\begin{cases} ax + by = c \\ px + qy = r \end{cases}$$
- Satu: $\dfrac{a}{p} \ne \dfrac{b}{q}$
- Tidak ada: $\dfrac{a}{p} = \dfrac{b}{q} \ne \dfrac{c}{r}$
- Tak hingga: $\dfrac{a}{p} = \dfrac{b}{q} = \dfrac{c}{r}$
:::

Syaratnya penyebutnya bukan nol. Kalau ada yang nol, periksa saja apakah persamaan kedua kelipatan dari yang pertama.

## Contoh bertahap | Dari memeriksa sampai mencari

:::bertahap
### Memeriksa sebuah sistem
Berapa banyak penyelesaian $3x - 6y = 12$ dan $x - 2y = 5$?
1. Bandingkan koefisien $x$: $\frac{3}{1} = 3$.
2. Bandingkan koefisien $y$: $\frac{-6}{-2} = 3$. Sama, jadi kedua garis searah.
3. Bandingkan ruas kanannya: $\frac{12}{5} = 2,4$. Berbeda.
4. Kedua garis sejajar, jadi tidak ada penyelesaian.
### Berimpit atau tidak?
Periksa $4x + 10y = 14$ dan $6x + 15y = 21$.
1. Bagi persamaan pertama dengan 2: $2x + 5y =$ [[7]]
2. Bagi persamaan kedua dengan [[3]] supaya koefisien $x$ juga 2.
3. Hasilnya $2x + 5y =$ [[7]]
4. Kedua persamaan sama, jadi penyelesaiannya [[tak hingga|takhingga|tak terhingga]].
### Mencari bilangan yang hilang
Sistem $3x + ny = 10$ dan $x - 4y = 6$ tidak punya penyelesaian. Berapa $n$?
jawab: -12
keliru: 12 | Besarnya benar. Periksa tandanya: koefisien $y$ di persamaan kedua negatif.
keliru: -4 | Kedua ruas kiri belum sebanding. Koefisien $x$ di persamaan pertama tiga kalinya.
keliru: -1 | Bandingkan dengan perkalian, bukan pengurangan.
bahas: Supaya sejajar, ruas kiri pertama harus 3 kali ruas kiri kedua: $n = 3 \times (-4) = -12$. Ruas kanannya $3 \times 6 = 18$, bukan 10, jadi garisnya memang sejajar dan tidak berimpit.
:::

## Jebakan umum | Jangan berhenti di ruas kiri

:::jebakan
### Kemiringan sama belum tentu sejajar
salah: Koefisiennya sebanding, jadi tidak ada penyelesaian
benar: Periksa juga ruas kanannya
Kalau ruas kanannya ikut sebanding, kedua garis berimpit dan penyelesaiannya tak hingga.
### Tak hingga bukan berarti apa saja
salah: Tak hingga penyelesaian, jadi $(0, 0)$ juga boleh
benar: Hanya titik di garis itu
Pada $x + y = 4$ dan $2x + 2y = 8$, titik $(1, 3)$ termasuk, tetapi $(0, 0)$ tidak.
:::

## Cek | Uji pemahamanmu

:::cek
Sistem mana yang **tidak** punya penyelesaian?
- [ ] $x + y = 7$ dan $x - y = 7$
- [x] $x - 3y = 2$ dan $2x - 6y = 5$
- [ ] $x - 3y = 2$ dan $2x - 6y = 4$
- [ ] $x + 3y = 2$ dan $3x + y = 2$
Petunjuk: Cari yang ruas kirinya kelipatan, tetapi ruas kanannya bukan.
Pembahasan: Ruas kiri $2x - 6y$ dua kali $x - 3y$, padahal 5 bukan dua kali 2. Pada pilihan ketiga ruas kanannya ikut dua kali, jadi berimpit.
:::

:::cek
Dina menulis dua petunjuk: "jumlah dua bilanganku 10" dan "dua kali jumlahnya 20". Bisakah kedua bilangan itu ditentukan?
- [ ] Bisa, jawabannya 5 dan 5
- [ ] Bisa, tetapi harus dengan grafik
- [x] Tidak, petunjuk kedua tidak menambah apa-apa
- [ ] Tidak, kedua petunjuknya bertentangan
Petunjuk: Tulis keduanya sebagai persamaan, lalu bandingkan.
Pembahasan: $x + y = 10$ dan $2x + 2y = 20$ adalah garis yang sama. Semua pasangan yang jumlahnya 10 cocok, misalnya 5 dan 5, tetapi juga 1 dan 9.
:::

:::cek
Garis $2x + y = 3$ dan $6x + 3y = t$ berimpit. Nilai $t$ adalah …
- [x] 9
- [ ] 3
- [ ] 6
- [ ] 1
Petunjuk: Persamaan kedua berapa kali persamaan pertama?
Pembahasan: Ruas kirinya dikali 3, jadi ruas kanannya juga: $t = 3 \times 3 = 9$. Kalau $t$ bukan 9, garisnya sejajar.
:::
