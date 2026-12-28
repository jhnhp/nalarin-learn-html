---
judul: Kapan Dua Fungsi Bisa Disambung
soal: 10 | 9 | 8
ringkas: Keluaran mesin pertama belum tentu diterima mesin kedua. Domain fungsi komposisi menyaring masukannya.
pola: matematika
sampul: gambar/jeruk-sortir.webp
skrip: komposisi
---

## Teka-teki | Jeruk yang tertahan

![Papan berlubang: jeruk kecil sudah jatuh ke kain biru di bawahnya, jeruk besar tertahan di atas papan](gambar/jeruk-sortir.webp)

Jeruk kecil lolos dari lubang papan, jeruk besar tertahan. Mesin kedua juga begitu: ia hanya menerima masukan tertentu.

:::tebak masukan-tertahan
Mesin $g(x) = 3x - 6$ mengirim keluarannya ke mesin $f(x) = \sqrt{x}$. Masukan mana yang tertahan di tengah jalan?
- * $x = 1$
- $x = 2$
- $x = 5$
terbukti: $g(1) = -3$, dan $\sqrt{-3}$ tidak ada. Masukan 2 menjadi 0, dan 5 menjadi 9. Keduanya lolos.
meleset: Hitung keluaran $g$ dulu. Masukan 1, 2, dan 5 menjadi $-3$, 0, dan 9. Hanya $-3$ yang ditolak $\sqrt{x}$.
:::

## Cari polanya | Disaring di tengah jalan

:::alat sambung Mana yang lolos sampai ujung?
Bola merah berarti ditolak mesin $f(x) = \sqrt{x}$. Ganti rumus $g(x)$, lalu geser masukannya.
misi: batas | Dengan $g(x) = 3x - 6$, cari masukan terkecil yang masih lolos
misi: semua | Dengan $g(x) = x^2 + 1$, coba lima masukan. Adakah yang ditolak?
misi: buntu | Dengan $g(x) = -x^2 - 2$, coba lima masukan. Adakah yang lolos?
:::

## Kenapa begitu | Tiga kemungkinan

Keluaran $g$ menjadi masukan $f$. Jadi yang dicocokkan adalah **range** $g$ dengan **domain** $f$.

:::svg gambar/tiga-keadaan.svg
Hanya keluaran di dalam domain $f$ yang bisa diteruskan.
:::

Buku halaman 105 meminta keadaan pertama: seluruh range $g$ ada di dalam domain $f$. Pada keadaan kedua, buang dulu masukan yang tertahan, dan syarat itu terpenuhi. Pada keadaan ketiga, $f \circ g$ tidak ada.

## Rumus dan syaratnya | Dua saringan

:::rumus Domain fungsi komposisi
$$D_{f \circ g} = \{x \in D_g \mid g(x) \in D_f\}$$

1. $x$ harus diterima $g$.
2. $g(x)$ harus diterima $f$.
:::

## Contoh bertahap | Dari saringan ke pertidaksamaan

:::bertahap
### Di bawah akar
Diketahui $f(x) = \sqrt{x - 1}$ dan $g(x) = 3x + 4$. Tentukan domain $(f \circ g)(x)$.
1. $g$ menerima semua bilangan.
2. $f$ menerima masukan yang paling kecil 1, jadi $3x + 4 \geq 1$.
3. $3x \geq -3$, jadi domainnya $x \geq -1$.
### Di penyebut
Diketahui $f(x) = \frac{1}{x - 2}$ dan $g(x) = x^2 - 7$. Tentukan domain $(f \circ g)(x)$.
1. $f$ menolak satu masukan, yaitu [[2]].
2. Jadi $x^2 - 7$ tidak boleh 2, dan $x^2$ tidak boleh [[9]].
3. Domainnya semua bilangan kecuali 3 dan [[-3|−3]].
### Akar di penyebut
Diketahui $f(x) = \frac{1}{\sqrt{x}}$ dan $g(x) = 12 - 3x$. Berapa bilangan bulat terbesar di domain $(f \circ g)(x)$?
jawab: 3
keliru: 4 | Di $x = 4$, $g(4) = 0$. Akarnya 0, dan 0 tidak boleh menjadi pembagi.
keliru: -3 | Periksa lagi tandanya: $-3x > -12$ dibagi $-3$.
bahas: $12 - 3x$ harus lebih besar dari 0, jadi $x < 4$. Bilangan bulat terbesarnya 3.
:::

## Jebakan umum | Syaratnya tersembunyi

:::jebakan
### Domain dibaca dari hasil akhirnya
salah: $f(x) = x^2$ dan $g(x) = \sqrt{x}$ menghasilkan $x$, jadi semua bilangan boleh masuk
benar: Domainnya $x \geq 0$
Masukan $-4$ sudah ditolak $\sqrt{x}$ sebelum sempat dikuadratkan.
### Syarat f dipasang di x
salah: $f(x) = \sqrt{x}$, jadi yang tidak boleh negatif adalah $x$
benar: Yang tidak boleh negatif adalah $g(x)$
Yang masuk ke mesin $f$ bukan $x$ lagi, melainkan $g(x)$.
:::

## Cek | Uji pemahamanmu

:::cek
Diketahui $f(x) = \sqrt{x}$ dan $g(x) = 15 - 5x$. Domain $(f \circ g)(x)$ adalah …

- [ ] $x \geq 0$
- [x] $x \leq 3$
- [ ] $x \geq 3$
- [ ] $x \leq 15$

Petunjuk: $15 - 5x$ tidak boleh negatif.
Pembahasan: $15 - 5x \geq 0$, jadi $-5x \geq -15$. Kedua ruas dibagi $-5$ dan tandanya berbalik: $x \leq 3$.
:::

:::cek
Range $g$ adalah $-6 \leq y \leq -1$, dan domain $f$ adalah $x \geq 0$. Apa akibatnya untuk $f \circ g$?

- [x] Tidak bisa dibentuk
- [ ] Semua masukan $g$ lolos
- [ ] Hanya sebagian masukan $g$ yang lolos
- [ ] Hasilnya selalu nol

Petunjuk: Adakah angka yang berada di kedua himpunan itu?
Pembahasan: Semua keluaran $g$ negatif, sedangkan $f$ hanya menerima bilangan yang tidak negatif. Tidak ada satu pun yang lolos.
:::

:::cek
Diketahui $f(x) = \frac{1}{x - 5}$ dan $g(x) = 2x - 3$. Domain $(f \circ g)(x)$ adalah semua bilangan kecuali …

- [ ] 5
- [ ] $\frac{3}{2}$
- [ ] 7
- [x] 4

Petunjuk: Masukan apa yang membuat $g(x) = 5$?
Pembahasan: $2x - 3 = 5$ terjadi saat $x = 4$. Di situ penyebutnya menjadi nol.
:::
