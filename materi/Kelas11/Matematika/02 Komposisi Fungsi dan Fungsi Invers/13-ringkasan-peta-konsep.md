---
judul: Rangkuman dan Latihan Campuran
ringkas: Komposisi menyambung dua fungsi. Fungsi invers menempuh jalan pulangnya.
pola: rangkuman
---

## Peta konsep | Pilih jalannya dari lambangnya

:::alur Menggabungkan dua fungsi
Catat domain setiap fungsi
**Lihat lambangnya**
- Tambah, kurang, kali: hitung keduanya di x yang sama
- Bagi: sama, lalu buang x yang membuat pembaginya nol
- Bundaran: kerjakan yang kanan dulu, hasilnya masuk ke yang kiri
:::

:::alur Membalik fungsi
Periksa dulu: apakah fungsinya bijektif?
**Lihat bentuknya**
- Linear atau pecahan: tulis y, lalu sendirikan x
- Kuadrat: potong domainnya di puncak, lalu akarkan
- Komposisi: balik satu per satu dari yang terakhir
- Grafik: tukar kedua angka setiap titiknya
:::

## Lembar rangkuman | Satu halaman untuk dicetak

:::rangkuman Rangkuman Komposisi Fungsi dan Fungsi Invers
Semua yang perlu diingat dari bab ini dalam satu lembar.

### Domain dan range
Domain: semua masukan yang diterima. Range: semua keluaran yang muncul. Penyebut tidak boleh nol, dan isi akar kuadrat tidak boleh negatif.

### Operasi fungsi
$(f \pm g)(x) = f(x) \pm g(x)$ dan $(f \cdot g)(x) = f(x) \cdot g(x)$. Domainnya $D_f \cap D_g$. Untuk $\frac{f}{g}$, buang $x$ yang membuat $g(x) = 0$.

### Fungsi komposisi
$$(f \circ g)(x) = f(g(x))$$
Kerjakan $g$ dulu. Di rumus $f$, setiap $x$ diganti $g(x)$.

### Domain komposisi
$x$ harus diterima $g$, dan $g(x)$ harus diterima $f$.

### Sifat komposisi
Tidak komutatif. Asosiatif: $(f \circ g) \circ h = f \circ (g \circ h)$. Identitas: $f \circ I = I \circ f = f$ dengan $I(x) = x$.

### Fungsi yang belum diketahui
$f$ diketahui: selesaikan persamaannya untuk $g(x)$. $g$ diketahui: misalkan $t = g(x)$, lalu ganti $x$.

### Syarat punya invers
Bijektif: setiap keluaran hanya punya satu masukan (injektif), dan range sama dengan kodomain (surjektif).

### Mencari rumus invers
Tulis $y = f(x)$, sendirikan $x$, lalu tukar namanya. Periksa dengan $f(f^{-1}(x)) = x$.

### Grafik invers
Bayangan terhadap garis $y = x$. Titik $(a, b)$ menjadi $(b, a)$. Domain dan range bertukar.

### Invers komposisi
$$(f \circ g)^{-1} = g^{-1} \circ f^{-1}$$
:::

## Jebakan umum | Cari yang pernah kamu lakukan

| Salah | Benar |
|---|---|
| $(f \circ g)(x)$ dimulai dari $f$ | Mulai dari $g$, yang dekat dengan $x$ |
| Domain dibaca dari rumus yang sudah disederhanakan | Domain dibaca dari fungsi asalnya |
| $f^{-1}(x)$ sama dengan $\frac{1}{f(x)}$ | $f^{-1}$ adalah fungsi yang membalik $f$ |
| $f \circ g$ sama dengan $g \circ f$ | Umumnya berbeda |
| Invers $f \circ g$ adalah $f^{-1} \circ g^{-1}$ | $g^{-1} \circ f^{-1}$ |

## Latihan campuran | Caranya tidak diberi tahu

:::cek
Diketahui $f(x) = \sqrt{x + 1}$ dan $g(x) = 8 - x$. Domain $(f \circ g)(x)$ adalah …

- [ ] $x \geq -1$
- [ ] $x \leq 8$
- [x] $x \leq 9$
- [ ] $x \geq 9$

Petunjuk: Susun dulu $f(g(x))$, lalu periksa isi akarnya.
Pembahasan: Isi akarnya $8 - x + 1 = 9 - x$. Supaya tidak negatif, $x \leq 9$.
:::

:::cek
Diketahui $f(x) = 4 - x$ dan $(f \circ g)(x) = x^2 - 2x$. Rumus $g(x)$ adalah …

- [x] $-x^2 + 2x + 4$
- [ ] $x^2 - 2x - 4$
- [ ] $x^2 - 2x + 4$
- [ ] $-x^2 + 2x - 4$

Petunjuk: Tulis $4 - g(x) = x^2 - 2x$.
Pembahasan: $g(x) = 4 - (x^2 - 2x) = -x^2 + 2x + 4$.
:::

:::cek
Diketahui $f(x) = ax - 5$ dan $f^{-1}(9) = 2$. Nilai $a$ adalah …

- [ ] 2
- [ ] $\frac{7}{9}$
- [ ] 4
- [x] 7

Petunjuk: $f^{-1}(9) = 2$ berarti $f(2) = 9$.
Pembahasan: $2a - 5 = 9$, jadi $2a = 14$ dan $a = 7$.
:::

:::cek
Fungsi $f(x) = 7$ untuk semua bilangan real tidak punya fungsi invers. Alasannya …

- [ ] $f$ bukan fungsi
- [x] semua masukan memberi keluaran yang sama
- [ ] rangenya kosong
- [ ] domainnya terlalu luas untuk dicari rangenya

Petunjuk: Kalau keluarannya 7, bisakah kamu menebak masukannya?
Pembahasan: Dari keluaran 7, masukannya bisa bilangan apa saja. Fungsi ini tidak injektif.
:::

:::kuis
Ada 3 paket, masing-masing 20 soal dengan pembahasan, tentang domain, operasi fungsi, komposisi, dan fungsi invers. Kerjakan satu paket dulu, lalu pakai yang lain untuk latihan tambahan.
:::
