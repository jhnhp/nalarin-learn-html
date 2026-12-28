---
judul: Tukar Urutan atau Kurungnya?
soal: 16 | 10, 19 | 4, 9
ringkas: Menukar dua mesin mengubah hasilnya. Mengelompokkan dua mesin menjadi satu tidak mengubah apa-apa.
pola: matematika
sampul: gambar/pabrik-roti.webp
skrip: komposisi
---

## Teka-teki | Pabrik roti

![Tiga mesin di satu ban berjalan: mesin hijau mengeluarkan adonan putih, mesin merah memanggangnya sampai cokelat, lalu roti masuk ke mesin biru](gambar/pabrik-roti.webp)

Mesin hijau membentuk adonan, mesin merah memanggang, dan mesin biru membungkus.

:::tebak pabrik-roti
Perubahan mana yang tetap menghasilkan roti yang sama?
- Pemanggang ditukar dengan pembungkus
- Pembentuk ditukar dengan pemanggang
- * Pembentuk dan pemanggang diganti satu mesin gabungan
terbukti: Urutan kerjanya tetap: bentuk, panggang, bungkus. Dua mesin itu hanya dianggap satu.
meleset: Menukar mesin mengubah urutan kerjanya, misalnya bungkusnya ikut terpanggang. Mesin gabungan tidak mengubah urutan itu.
:::

## Cari polanya | Susun tiga mesin

:::alat tiga-mesin Masukannya selalu 2
Tukar urutan mesinnya, lalu pindahkan kurungnya dengan tombol di atas.
misi: empatsembilan | Susun mesinnya supaya 2 menjadi 49
misi: seratus | Susun mesinnya supaya 2 menjadi 100
misi: sebelas | Susun mesinnya supaya 2 menjadi 11
misi: kurung | Dengan satu susunan, coba kedua letak kurungnya
:::

Setiap susunan memberi hasil yang berbeda. Letak kurungnya tidak pernah mengubah hasil.

## Kenapa begitu | Jalannya sama

Di mana pun kurungnya, $x$ tetap melewati $h$, lalu $g$, lalu $f$.

:::svg gambar/tiga-langkah.svg
Lengkung atas menggabungkan $h$ dan $g$. Lengkung bawah menggabungkan $g$ dan $f$. Keduanya berakhir di tempat yang sama.
:::

Urutan lain cerita. Toko memberi diskon 15% dan potongan Rp40.000. Mana yang lebih murah kalau dikerjakan lebih dulu?

:::alat belanja Diskon dulu atau potongan dulu?
Mesin biru memberi diskon, mesin jingga memotong Rp40.000.
misi: pas | Cari harga awal yang menjadi Rp130.000 kalau diskonnya dulu
misi: tiga | Coba tiga harga, lalu bandingkan selisihnya
:::

Selisihnya selalu Rp6.000, yaitu 15% dari Rp40.000. Kalau potongannya dulu, potongan itu ikut terkena diskon.

## Rumus dan syaratnya | Sifat komposisi

:::rumus Asosiatif dan identitas
$$(f \circ g) \circ h = f \circ (g \circ h)$$
$$f \circ I = I \circ f = f$$

**Fungsi identitas** $I(x) = x$ mengeluarkan masukannya tanpa perubahan. Komposisi **tidak komutatif**: $f \circ g$ dan $g \circ f$ umumnya berbeda.
:::

## Contoh bertahap | Dimasukkan berkali-kali

:::bertahap
### Fungsi masuk ke dirinya sendiri
Diketahui $f(x) = \frac{x}{x + 1}$. Tentukan $(f \circ f)(x)$.
1. Setiap $x$ diganti $\frac{x}{x + 1}$, di atas dan di bawah.
2. Bagian bawahnya $\frac{x}{x + 1} + 1 = \frac{2x + 1}{x + 1}$.
3. Atas dan bawah sama-sama per $(x + 1)$, jadi tinggal $(f \circ f)(x) = \frac{x}{2x + 1}$.
4. Kedua penyebutnya tidak boleh nol, jadi $x \neq -1$ dan $x \neq -\frac{1}{2}$.
### Tiga fungsi, dari yang paling dalam
Diketahui $f(x) = 10 - x$, $g(x) = x^2$, dan $h(x) = x + 1$. Hitung $(f \circ g \circ h)(3)$.
1. Mulai dari yang paling kanan: $h(3) =$ [[4]].
2. Lalu $g(4) =$ [[16]].
3. Terakhir $f(16) =$ [[-6|−6]].
### Kapan boleh ditukar?
Diketahui $f(x) = 4x + 6$ dan $g(x) = 3x + k$. Berapa $k$ supaya $f \circ g = g \circ f$?
jawab: 4
keliru: 6 | Penambahnya tidak harus sama. Dengan $k = 6$, $f(g(0)) = 30$ tetapi $g(f(0)) = 24$.
keliru: 3 | Tulis dulu kedua komposisinya, lalu samakan bagian tanpa $x$.
bahas: $f(g(x)) = 12x + 4k + 6$ dan $g(f(x)) = 12x + 18 + k$. Keduanya sama kalau $3k = 12$, jadi $k = 4$.
:::

## Jebakan umum | Asosiatif bukan komutatif

:::jebakan
### Kurung dan urutan tertukar
salah: Komposisi asosiatif, jadi $f \circ g$ boleh ditulis $g \circ f$
benar: Yang boleh dipindah hanya kurungnya
Urutan $h$, $g$, $f$ tidak berubah saat kurungnya dipindah.
### Komposisi dikira kuadrat
salah: $(f \circ f)(x)$ dihitung sebagai $f(x)$ dikali $f(x)$
benar: $(f \circ f)(x) = f(f(x))$
Dengan $f(x) = x + 4$, hasilnya $x + 8$, bukan $(x + 4)^2$.
:::

## Cek | Uji pemahamanmu

:::cek
Diketahui $f(x) = 5 - x$. Rumus $(f \circ f)(x)$ adalah …

- [ ] $5 - x$
- [ ] $(5 - x)^2$
- [x] $x$
- [ ] $10 - x$

Petunjuk: Masukkan $5 - x$ ke dalam $5 - x$, lengkap dengan kurungnya.
Pembahasan: $5 - (5 - x) = 5 - 5 + x = x$. Dikerjakan dua kali, fungsi ini mengembalikan masukannya.
:::

:::cek
Diketahui $f(x) = 2x$, $g(x) = x - 6$, dan $h(x) = x^2$. Nilai $(f \circ g \circ h)(4)$ adalah …

- [ ] 4
- [ ] 26
- [ ] 10
- [x] 20

Petunjuk: Yang dikerjakan lebih dulu adalah $h$.
Pembahasan: $h(4) = 16$, lalu $g(16) = 10$, lalu $f(10) = 20$.
:::

:::cek
Pernyataan mana yang berlaku untuk semua fungsi yang bisa dikomposisikan?

- [ ] $(f \circ g)(x)$ sama dengan $(g \circ f)(x)$
- [x] $((f \circ g) \circ h)(x)$ sama dengan $(f \circ (g \circ h))(x)$
- [ ] $(f \circ f)(x)$ sama dengan $f(x)$ dikali $f(x)$
- [ ] $(f \circ I)(x)$ sama dengan $x$

Petunjuk: Cari pernyataan yang hanya memindahkan kurung.
Pembahasan: Komposisi bersifat asosiatif, jadi kurungnya boleh dipindah. Komposisi dengan $I$ menghasilkan $f(x)$, bukan $x$.
:::
