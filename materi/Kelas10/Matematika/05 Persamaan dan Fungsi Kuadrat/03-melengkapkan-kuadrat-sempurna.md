---
judul: Melengkapkan Kuadrat
soal: 7
ringkas: Tidak semua ubin mau menjadi persegi panjang. Kalau begitu, buat saja menjadi persegi, lalu isi pojok yang kosong.
pola: matematika
sampul: gambar/ubin-pojok.webp
skrip: kuadrat
---

## Teka-teki | Persegi yang kurang satu pojok

![Satu ubin biru dengan tiga ubin jingga di kanan dan tiga di atasnya; pojoknya kosong, dan ubin hijau tersusun di sampingnya](gambar/ubin-pojok.webp)

Susunan ini terdiri atas $x^2$ dan $6x$. Hampir menjadi persegi, tetapi satu pojoknya kosong.

:::tebak pojok
Berapa ubin hijau $1 \times 1$ yang dibutuhkan untuk mengisi pojok itu?
- 6
- * 9
- 12
terbukti: Pojoknya berukuran $3 \times 3$.
meleset: Ada 3 ubin jingga di tiap sisi, jadi pojoknya berukuran $3 \times 3$, yaitu 9.
:::

## Cari polanya | Isi pojoknya

:::alat lengkapi Lengkapi menjadi persegi
Suku $bx$ selalu dibagi dua sama rata.
misi: sepuluh | Lengkapi $x^2 + 10x$
misi: ganjil | Lengkapi satu bentuk dengan $b$ ganjil
misi: enam | Cari $b$ yang pojoknya tepat 36
:::

## Kenapa begitu | Separuh di kanan, separuh di bawah

Setiap sisi mendapat separuh dari $b$. Pojoknya menjadi persegi yang sisinya juga separuh dari $b$, jadi luasnya $\left(\frac{b}{2}\right)^2$.

:::sejarah Digambar sejak abad ke-9
Al-Khwarizmi di Baghdad menyelesaikan $x^2 + 10x = 39$ dengan menggambar persegi. Setelah pojok-pojoknya diisi, luasnya menjadi 64. Sisinya 8, jadi $x = 3$. Ia membagi $10x$ menjadi empat potong, bukan dua, tetapi hasilnya sama. Sumber: [MacTutor, Universitas St Andrews](https://mathshistory.st-andrews.ac.uk/Biographies/Al-Khwarizmi/).
:::

## Rumus dan syaratnya | Berlaku untuk semua b

:::rumus Kuadrat sempurna
$$x^2 + bx + \left(\frac{b}{2}\right)^2 = \left(x + \frac{b}{2}\right)^2$$
:::

Gunanya: persamaan yang sulit difaktorkan bisa diubah menjadi $(x + m)^2 = n$, lalu diakarkan. Syaratnya, koefisien $x^2$ harus 1.

## Contoh bertahap | Tambahkan di kedua ruas

:::bertahap
### Hasilnya bilangan bulat
Selesaikan $x^2 + 8x - 20 = 0$.
1. Pindahkan konstantanya: $x^2 + 8x = 20$.
2. Separuh dari 8 adalah 4, dan kuadratnya 16. Tambahkan 16 ke **kedua** ruas: $x^2 + 8x + 16 = 36$.
3. Tulis sebagai kuadrat: $(x + 4)^2 = 36$.
4. Jadi $x + 4 = 6$ atau $x + 4 = -6$. Akarnya $x = 2$ atau $x = -10$.
### Hasilnya bentuk akar
Selesaikan $x^2 - 10x + 7 = 0$.
1. Pindahkan konstantanya: $x^2 - 10x = -7$.
2. Bilangan yang ditambahkan adalah [[25]].
3. Ruas kanannya menjadi [[18]], jadi $(x - 5)^2 = 18$.
4. Karena $\sqrt{18} = 3\sqrt{2}$, akarnya $x = 5 + 3\sqrt{2}$ atau $x = 5 - 3\sqrt{2}$.
### Coba sendiri
Persamaan $x^2 + 14x + 40 = 0$ ditulis menjadi $(x + 7)^2 = n$. Berapa nilai $n$?
jawab: 9
keliru: 49 | 49 baru bilangan pelengkapnya. Di ruas kanan masih ada $-40$.
keliru: 89 | Kalau 40 dipindahkan ke ruas kanan, tandanya menjadi negatif.
bahas: $x^2 + 14x + 49 = -40 + 49 = 9$, jadi $(x + 7)^2 = 9$. Akarnya $-4$ dan $-10$.
:::

## Jebakan umum | Kedua ruas harus tetap sama

:::jebakan
### Menambah di satu ruas saja
salah: $x^2 + 8x = 20$ menjadi $x^2 + 8x + 16 = 20$
benar: $x^2 + 8x + 16 = 36$
Bilangan yang ditambahkan di kiri harus ditambahkan juga di kanan.
### Koefisien $x^2$ belum 1
salah: $2x^2 + 12x = 14$, jadi pelengkapnya 36
benar: $x^2 + 6x = 7$, jadi pelengkapnya 9
Bagi semua suku dengan $a$ sebelum melengkapkan.
:::

## Cek | Uji pemahamanmu

:::cek
Supaya $x^2 - 16x$ menjadi kuadrat sempurna, harus ditambahkan …

- [ ] 16
- [ ] 32
- [ ] 256
- [x] 64

Petunjuk: Bagi dua dulu, baru dikuadratkan.
Pembahasan: Separuh dari $-16$ adalah $-8$, dan kuadratnya 64. Hasilnya $(x - 8)^2$.
:::

:::cek
Persamaan $x^2 + 4x - 9 = 0$ dapat ditulis menjadi …

- [x] $(x + 2)^2 = 13$
- [ ] $(x + 2)^2 = 5$
- [ ] $(x + 2)^2 = 9$
- [ ] $(x + 4)^2 = 25$

Petunjuk: Pindahkan 9, lalu tambahkan 4 ke kedua ruas.
Pembahasan: $x^2 + 4x = 9$, lalu $x^2 + 4x + 4 = 13$. Pilihan ketiga lupa menambah 4 di ruas kanan.
:::

:::cek
Persamaan $3x^2 - 18x - 21 = 0$ diselesaikan dengan melengkapkan kuadrat. Akar-akarnya adalah …

- [ ] 3 dan $-3$
- [ ] 1 dan $-7$
- [x] 7 dan $-1$
- [ ] 10 dan $-4$

Petunjuk: Bagi semua suku dengan 3 lebih dulu.
Pembahasan: $x^2 - 6x = 7$, lalu $(x - 3)^2 = 16$. Jadi $x - 3 = 4$ atau $x - 3 = -4$, dan akarnya 7 dan $-1$.
:::
