---
judul: Mengalikan dan Membagi Fungsi
soal: 14 | 7 | 1, 2
ringkas: Peserta wisatanya dua kali lebih banyak, tetapi biaya per orangnya tidak menjadi setengah. Grafiknya menjelaskan sebabnya.
pola: matematika
sampul: gambar/bus-wisata.webp
skrip: komposisi
---

## Teka-teki | Patungan naik bus

![Lima siswa dengan ransel antre di depan pintu bus wisata](gambar/bus-wisata.webp)

Sewa busnya Rp1.200.000, berapa pun penumpangnya. Tiket masuk tempat wisatanya Rp25.000 per orang.

:::tebak dua-kali
Peserta bertambah dari 20 menjadi 40 orang. Biaya per orangnya menjadi …
- Tepat setengahnya
- * Lebih dari setengahnya
- Kurang dari setengahnya
terbukti: Biayanya turun dari Rp85.000 menjadi Rp55.000. Sewa busnya terbagi, tiket masuknya tidak.
meleset: Biayanya turun dari Rp85.000 menjadi Rp55.000, masih di atas setengahnya. Yang terbagi hanya sewa bus. Tiket masuk tetap dibayar penuh oleh setiap orang.
:::

## Cari polanya | Isi busnya

:::alat patungan Bagi biayanya
Tambah pesertanya, lalu ikuti titik hijau di grafik.
misi: enamlima | Buat biaya per orang tepat Rp65.000
misi: seratus | Cari peserta paling sedikit supaya biayanya tidak lebih dari Rp100.000 per orang
misi: kosong | Kosongkan busnya, lalu baca hasilnya
:::

Biaya per orang adalah hasil bagi dua fungsi: biaya seluruhnya $T(n)$ dibagi banyak peserta $n$. Kedua fungsi itu menerima $n = 0$, tetapi hasil baginya tidak.

## Kenapa begitu | Tinggi dikali tinggi

Perkalian fungsi juga dikerjakan di masukan yang sama. Contohnya peredam kejut motor: goyangannya adalah getaran dikali **amplop** yang menyusut.

:::alat redam Goyangan yang mereda
Ubah kekuatan peredamnya, lalu baca ketiga grafik pada saat yang sama.
misi: tanpa | Lepas peredamnya
misi: satu | Atur supaya amplopnya tinggal 1 cm di detik ke-2
:::

Saat $s(t) = 1$, goyangannya menyentuh amplop. Saat $s(t) = 0$, goyangannya nol, setinggi apa pun amplopnya.

## Rumus dan syaratnya | Satu syarat tambahan

:::rumus Hasil kali dan hasil bagi fungsi
$$(f \cdot g)(x) = f(x) \cdot g(x)$$
$$\left(\frac{f}{g}\right)(x) = \frac{f(x)}{g(x)}, \quad g(x) \neq 0$$

Domainnya $D_f \cap D_g$. Untuk hasil bagi, keluarkan juga setiap $x$ yang membuat $g(x) = 0$.
:::

:::svg gambar/lubang.svg
$\frac{x^2 + x - 2}{x - 1}$ bisa disederhanakan menjadi $x + 2$, tetapi $x = 1$ tetap ditolak. Grafiknya berlubang di $(1, 3)$.
:::

:::info Catatan buku
Halaman 96 menulis bahwa pembagi $g$ tidak boleh bernilai $f$. Maksudnya tidak boleh bernilai 0.
:::

## Contoh bertahap | Syaratnya dibaca lebih dulu

:::bertahap
### Kali dan bagi
Diketahui $f(x) = x^2 - 4x$ dan $g(x) = x - 4$. Tentukan $(f \cdot g)(x)$ dan $\left(\frac{f}{g}\right)(x)$.
1. Hasil kalinya $(x^2 - 4x)(x - 4) = x^3 - 8x^2 + 16x$.
2. Pembaginya nol saat $x = 4$, jadi 4 dikeluarkan.
3. Hasil baginya $\frac{x(x - 4)}{x - 4} = x$, dengan syarat $x \neq 4$.
### Akar dibagi kuadrat
Tentukan domain $\frac{f}{g}$ dengan $f(x) = \sqrt{x}$ dan $g(x) = x^2 - 25$.
1. Akar hanya menerima $x \geq$ [[0]].
2. Pembaginya nol saat $x = 5$ atau $x =$ [[-5]].
3. $-5$ sudah ditolak akar, jadi domainnya $x \geq 0$ kecuali $x =$ [[5]].
### Dari nilai fungsinya
Diketahui $f(4) = -6$ dan $g(4) = -3$. Berapa $(f \cdot g)(4) + \left(\frac{f}{g}\right)(4)$?
jawab: 20
keliru: 16 | Hasil baginya 2, bukan $-2$.
keliru: -20 | Negatif dikali negatif hasilnya positif. Begitu juga kalau dibagi.
bahas: $-6 \times (-3) = 18$ dan $-6 : (-3) = 2$. Jumlahnya 20.
:::

## Jebakan umum | Disederhanakan dulu, syaratnya hilang

:::jebakan
### Domain dari bentuk sederhananya
salah: $\frac{x^2 - 4x}{x - 4}$ sama dengan $x$, jadi semua bilangan boleh masuk
benar: Domainnya $x \neq 4$
Di $x = 4$, fungsi asalnya berisi pembagian dengan nol.
### Dikira menyambung dua fungsi
salah: $(f \cdot g)(x)$ dikira $f(g(x))$
benar: $(f \cdot g)(x) = f(x) \cdot g(x)$
Titik berarti dikalikan. Menyambung dua fungsi ditulis $f \circ g$, dan dibahas di [pelajaran berikutnya](#konsep-komposisi-fungsi).
:::

## Cek | Uji pemahamanmu

:::cek
Diketahui $f(x) = x + 2$ dan $g(x) = x^2 - 3x$. Domain $\left(\frac{f}{g}\right)(x)$ adalah …

- [ ] $x \neq 3$
- [ ] $x \neq -2$
- [x] $x \neq 0$ dan $x \neq 3$
- [ ] $x \neq -2$, $x \neq 0$, dan $x \neq 3$

Petunjuk: Hanya pembaginya yang tidak boleh nol. Faktorkan $g(x)$.
Pembahasan: $g(x) = x(x - 3)$ bernilai nol saat $x = 0$ atau $x = 3$. Saat $x = -2$ hasilnya 0 dibagi 10, dan itu boleh.
:::

:::cek
Diketahui $f(x) = 2x - 1$ dan $g(x) = x + 5$. Rumus $(f \cdot g)(x)$ adalah …

- [x] $2x^2 + 9x - 5$
- [ ] $2x^2 - 5$
- [ ] $2x^2 + 11x - 5$
- [ ] $3x + 4$

Petunjuk: Kalikan setiap suku dengan setiap suku.
Pembahasan: $(2x - 1)(x + 5) = 2x^2 + 10x - x - 5 = 2x^2 + 9x - 5$.
:::

:::cek
Panitia menyewa tenda Rp900.000 dan menyediakan makan Rp30.000 per tamu. Kalau tamunya terus bertambah, biaya per tamu akan …

- [ ] mendekati nol
- [x] mendekati Rp30.000, tetapi selalu di atasnya
- [ ] tetap Rp930.000
- [ ] turun sampai di bawah Rp30.000

Petunjuk: Biaya per tamunya Rp30.000 ditambah bagian dari sewa tenda.
Pembahasan: Biaya per tamunya $\frac{900.000}{n} + 30.000$. Bagian sewanya makin kecil, tetapi tidak pernah nol, jadi biayanya mendekati Rp30.000 dari atas.
:::
