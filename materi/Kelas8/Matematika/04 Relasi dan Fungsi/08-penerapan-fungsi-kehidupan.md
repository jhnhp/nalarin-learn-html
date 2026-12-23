---
judul: Fungsi untuk Tarif dan Sandi
soal: 12, 17, 18, 19, 20
ringkas: Ongkos kirim dan pesan rahasia memakai ide yang sama: satu masukan, satu hasil, dan kadang harus dibaca mundur.
pola: matematika
sampul: gambar/buka-sandi.webp
skrip: fungsi
---
## Teka-teki | Apa arti GRQDW?

![Roda sandi kayu, amplop, dan kertas bertulisan GRQDW](gambar/buka-sandi.webp)

Seorang teman mengirim pesan **GRQDW**. Katanya, setiap huruf digeser beberapa tempat dalam urutan alfabet.

:::tanya
Bagaimana mengembalikan pesannya kalau kamu tidak tahu besar geserannya?
:::

## Cari polanya | Putar rodanya

:::alat sandi Pecahkan pesannya
Huruf luar adalah huruf asli, huruf dalam adalah sandinya. Geser $k$ sampai pesannya terbaca.
misi: satu | Pecahkan Pesan 1
misi: dua | Pecahkan Pesan 2
:::

## Kenapa begitu | Sandi harus bisa dibalik

Menyandikan berarti memasukkan huruf ke fungsi. Membaca sandi berarti berjalan mundur dari hasil ke masukan. Ini hanya bisa kalau tidak ada dua huruf dengan sandi yang sama, yaitu kalau fungsinya **korespondensi satu-satu**.

Berjalan mundur berarti membalik operasinya, mulai dari yang terakhir.

## Rumus dan syaratnya | Menyusun rumus dari cerita

:::rumus Biaya dengan bagian tetap
$$\text{biaya} = \text{harga per satuan} \times x + \text{biaya tetap}$$

- **Per satuan** dikalikan dengan $x$.
- **Biaya tetap** dibayar sekali, berapa pun nilai $x$.
:::

:::contoh Sewa sepeda
Contoh tarif: sewa sepeda Rp8.000 per jam, ditambah helm Rp5.000 sekali bayar. Seseorang membayar Rp37.000. Berapa jam ia menyewa?

1. Rumusnya $S(x) = 8.000x + 5.000$, dengan $x$ dalam jam.
2. Biayanya sudah diketahui: $8.000x + 5.000 = 37.000$.
3. Kurangi biaya tetapnya: $8.000x = 32.000$.
4. Bagi dengan harga per jam: $x = 4$.

Jawaban: 4 jam
:::

:::svg gambar/biaya-tetap.svg
Bagian helm sama tinggi di setiap batang. Yang bertambah hanya sewanya.
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Menyandikan dengan rumus
Huruf A sampai Z diberi nomor 1 sampai 26. Sandinya $f(n) = 4n - 1$. Tulis sandi kata "CEK".
1. C nomor 3: $f(3) = 12 - 1 = 11$.
2. E nomor 5: $f(5) = 20 - 1 = 19$.
3. K nomor 11: $f(11) = 44 - 1 = 43$.
4. Sandinya 11 19 43.
### Membaca sandi
Dengan aturan yang sama, huruf apa yang sandinya 27?
1. Tulis persamaannya: $4n - 1 = 27$.
2. Tambah 1: $4n =$ [[28]]
3. Bagi 4: $n =$ [[7]]
4. Huruf nomor 7 adalah G.
### Giliranmu
Contoh tarif: sebuah percetakan meminta Rp1.500 per lembar stiker dan Rp20.000 sekali untuk desain. Dengan Rp95.000, berapa lembar stiker yang bisa dicetak?
jawab: 50
satuan: lembar
keliru: 63 | Kurangi dulu biaya desainnya sebelum membagi.
keliru: 75000 | Itu uang yang tersisa untuk stiker. Bagi dengan harga per lembar.
keliru: 76 | Biaya desain dikurangkan dari uangnya, bukan ditambahkan.
bahas: $1.500x + 20.000 = 95.000$, jadi $1.500x = 75.000$ dan $x = 50$.
:::

## Jebakan umum | Biaya tetap ikut dikali

:::jebakan
### Semua biaya dijumlahkan lalu dikali
salah: Biaya sewa sepeda $S(x) = 13.000x$
benar: Biaya sewa sepeda $S(x) = 8.000x + 5.000$
Helm dibayar sekali, tidak setiap jam.
### Urutan membalik salah
salah: Sandi 27 dibagi 4 dulu, lalu ditambah 1
benar: Sandi 27 ditambah 1 dulu, lalu dibagi 4
Operasi yang terakhir dikerjakan harus dibalik lebih dulu.
:::

## Cek | Uji pemahamanmu

:::cek
Sebuah bak berisi 40 liter air. Air ditambah 6 liter setiap menit. Isi bak setelah $t$ menit adalah …

- [ ] $V(t) = 40t + 6$
- [x] $V(t) = 6t + 40$
- [ ] $V(t) = 46t$
- [ ] $V(t) = 40 - 6t$

Petunjuk: Yang terjadi setiap menit dikalikan dengan $t$.
Pembahasan: Isi awal 40 liter hanya dihitung sekali, dan 6 liter bertambah setiap menit. Jadi $V(t) = 6t + 40$.
:::

:::cek
Huruf A sampai Z diberi nomor 1 sampai 26 dan disandikan dengan $f(n) = 5n + 2$. Sandi 52 7 67 berarti …

- [ ] MAJ
- [ ] KAM
- [ ] JAL
- [x] JAM

Petunjuk: Kurangi 2, lalu bagi 5.
Pembahasan: $(52 - 2) : 5 = 10$ (J), $(7 - 2) : 5 = 1$ (A), dan $(67 - 2) : 5 = 13$ (M).
:::

:::cek
Tarif parkir Rp3.000 untuk jam pertama dan Rp2.000 untuk setiap jam berikutnya. Biaya parkir $t$ jam ($t \ge 1$, bilangan bulat) adalah …

- [ ] $P(t) = 3.000t + 2.000$
- [ ] $P(t) = 2.000t + 3.000$
- [x] $P(t) = 2.000t + 1.000$
- [ ] $P(t) = 5.000t$

Petunjuk: Uji setiap rumus dengan $t = 1$ dan $t = 2$.
Pembahasan: Untuk 1 jam Rp3.000 dan untuk 2 jam Rp5.000. Hanya $2.000t + 1.000$ yang cocok dengan keduanya.
:::
