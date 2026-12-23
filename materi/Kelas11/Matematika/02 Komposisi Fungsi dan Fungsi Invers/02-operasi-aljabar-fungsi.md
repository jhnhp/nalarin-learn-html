---
judul: Menjumlah dan Mengurangkan Fungsi
soal: 1, 17, 18 | 2 | 7
ringkas: Harga jualnya lebih tinggi daripada biaya per kaus, tetapi usahanya masih rugi. Grafik labanya menunjukkan kapan itu berakhir.
pola: matematika
sampul: gambar/sablon.webp
skrip: komposisi
---

## Teka-teki | Laku sepuluh kaus

![Meja sablon berisi kaus yang baru dicetak dan bingkai sablon, dengan kaus lain dijemur di belakangnya](gambar/sablon.webp)

Alat sablonnya dibeli Rp300.000. Setiap kaus menghabiskan Rp35.000 dan dijual Rp60.000.

:::tebak sepuluh-kaus
Sepuluh kaus sudah terjual. Bagaimana keuangan usahanya?
- Untung Rp250.000
- Balik modal
- * Rugi Rp50.000
terbukti: Pendapatannya Rp600.000. Biayanya Rp350.000 untuk kaus ditambah Rp300.000 untuk alat, jadi Rp650.000.
meleset: Setiap kaus memang menyisakan Rp25.000, tetapi alatnya belum tertutup. Pendapatannya Rp600.000 dan biayanya Rp650.000, jadi rugi Rp50.000.
:::

## Cari polanya | Jarak antara dua garis

:::alat sablon Geser banyak kausnya
Batang di antara kedua garis menunjukkan labanya. Batang yang sama digambar lagi di grafik bawah.
misi: rugi | Cari banyak kaus saat ruginya Rp100.000
misi: impas | Cari titik balik modalnya
misi: untung | Cari banyak kaus saat untungnya Rp250.000
:::

Tinggi grafik laba selalu sama dengan selisih kedua garis di atasnya. Jadi laba adalah fungsi baru yang dibuat dari dua fungsi lama.

$$L(x) = P(x) - B(x)$$

## Kenapa begitu | Dihitung di masukan yang sama

Setiap $x$ dihitung dulu di kedua fungsi, baru hasilnya digabungkan. Dua bunyi yang bertemu juga begitu: tinggi gelombangnya dijumlahkan pada saat yang sama.

:::alat gelombang Dua bunyi dijumlahkan
Geser gelombang jingga, lalu baca tingginya di garis putus-putus.
misi: keras | Buat bunyi yang paling keras
misi: senyap | Buat kedua bunyi saling menghapus
:::

[Penyuara telinga peredam bising](https://www.sciencefocus.com/science/how-do-noise-cancelling-headphones-cancel-sounds/) memakai cara kedua. Mikrofonnya menangkap bising dari luar, lalu pengerasnya membuat gelombang yang berlawanan.

## Rumus dan syaratnya | Domainnya irisan

:::rumus Jumlah dan selisih fungsi
$$(f + g)(x) = f(x) + g(x)$$
$$(f - g)(x) = f(x) - g(x)$$

Domainnya $D_f \cap D_g$, yaitu masukan yang diterima **kedua** fungsi.
:::

Contohnya $f(x) = \sqrt{x + 1}$ dan $g(x) = \sqrt{5 - x}$:

:::svg gambar/irisan-domain.svg
$f$ menerima $x \geq -1$, dan $g$ menerima $x \leq 5$. Jumlahnya hanya menerima bagian yang bertumpuk.
:::

## Contoh bertahap | Dari rumus dan dari angka

:::bertahap
### Mengurangkan seluruhnya
Diketahui $f(x) = 3x^2 - x$ dan $g(x) = 5x - 4$. Tentukan $(f - g)(x)$.
1. Beri kurung pada fungsi yang dikurangkan: $3x^2 - x - (5x - 4)$.
2. Buka kurungnya: $3x^2 - x - 5x + 4$.
3. Gabungkan: $(f - g)(x) = 3x^2 - 6x + 4$.
### Jarak berhenti mobil
Sebelum pengemudi sempat mengerem, mobil masih melaju $S(v) = v$ meter. Setelah direm, mobil meluncur $D(v) = \frac{v^2}{10}$ meter lagi. Kecepatan $v$ dalam m/s.
1. Pada 10 m/s, jarak berhentinya $10 + 10 =$ [[20]] m.
2. Pada 20 m/s, jarak berhentinya $20 + 40 =$ [[60]] m.
3. Kecepatannya dua kali, jarak berhentinya [[3]] kali.
### Dari nilai fungsinya
Diketahui $f(2) = -3$ dan $(f + g)(2) = 4$. Berapa $g(2)$?
jawab: 7
keliru: 1 | Angka 4 sudah hasil penjumlahannya. $-3$ ditambah berapa menjadi 4?
keliru: -7 | Periksa tandanya: $-3 + (-7) = -10$, bukan 4.
bahas: $-3 + g(2) = 4$, jadi $g(2) = 4 + 3 = 7$.
:::

## Jebakan umum | Kurung yang hilang

:::jebakan
### Tanda kurang hanya untuk suku pertama
salah: $x^2 + 4 - (3x - 1)$ menjadi $x^2 - 3x + 3$
benar: $x^2 - 3x + 5$
Tanda kurang berlaku untuk semua isi kurung, jadi $-1$ berubah menjadi $+1$.
### Domain dibaca dari hasilnya
salah: $\sqrt{x} - \sqrt{x}$ hasilnya 0, jadi semua bilangan boleh masuk
benar: Domainnya tetap $x \geq 0$
Masukannya harus diterima kedua fungsi asalnya dulu.
:::

## Cek | Uji pemahamanmu

:::cek
Diketahui $f(x) = x^2 + 4x$ dan $g(x) = 6 - x$. Rumus $(f - g)(x)$ adalah …

- [ ] $x^2 + 3x - 6$
- [x] $x^2 + 5x - 6$
- [ ] $x^2 + 3x + 6$
- [ ] $x^2 + 5x + 6$

Petunjuk: Tulis $g(x)$ di dalam kurung sebelum dikurangkan.
Pembahasan: $x^2 + 4x - (6 - x) = x^2 + 4x - 6 + x = x^2 + 5x - 6$.
:::

:::cek
Diketahui $f(x) = \sqrt{x - 3}$ dan $g(x) = \sqrt{8 - x}$. Domain $(f + g)(x)$ adalah …

- [ ] $x \geq 3$
- [ ] $x \leq 8$
- [x] $3 \leq x \leq 8$
- [ ] $x \leq 3$ atau $x \geq 8$

Petunjuk: Masukannya harus diterima $f$ dan juga $g$.
Pembahasan: $f$ menerima $x \geq 3$ dan $g$ menerima $x \leq 8$. Yang diterima keduanya $3 \leq x \leq 8$.
:::

:::cek
Peralatan jualan es buah dibeli Rp120.000. Bahannya Rp4.000 per gelas, dan setiap gelas dijual Rp7.000. Paling sedikit berapa gelas harus terjual supaya **untung**?

- [ ] 18 gelas
- [ ] 30 gelas
- [ ] 40 gelas
- [x] 41 gelas

Petunjuk: Setiap gelas menyisakan Rp3.000. Untung berarti labanya lebih dari nol.
Pembahasan: Labanya $3.000x - 120.000$. Pada 40 gelas labanya nol, jadi baru untung pada gelas ke-41.
:::
