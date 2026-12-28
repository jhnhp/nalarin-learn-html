---
judul: Kuadrat dan Selisih Kuadrat
ringkas: Kain batik persegi dipasangi bingkai selebar 3 cm. Berapa panjang sisi luarnya?
pola: matematika
sampul: gambar/bingkai-batik.webp
skrip: luas
---
## Teka-teki | Seberapa besar bingkainya?

![Kain batik berbentuk persegi di dalam bingkai kayu di meja kerja. Penggaris menunjukkan lebar bilah bingkainya 3 cm](gambar/bingkai-batik.webp)

Kain batik ini persegi dengan sisi $x$ cm. Bilah bingkainya selebar 3 cm.

:::tebak bingkai
Panjang sisi luar bingkai, dalam cm, adalah …
- $x + 3$
- * $x + 6$
- $3x$
terbukti: Bingkainya ada di kiri dan di kanan, jadi sisinya bertambah $3 + 3 = 6$ cm. Luas seluruhnya $(x + 6)^2$ cm².
meleset: Bingkainya menambah 3 cm di kiri dan 3 cm lagi di kanan. Jadi sisi luarnya $x + 6$ cm dan luas seluruhnya $(x + 6)^2$ cm².
:::

## Cari polanya | Papan yang hilang dan papan yang pindah

:::alat kuadrat Papan persegi bersisi x + b
Bandingkan $(x + b)^2$ dengan $x^2 + b^2$.
misi: hilang | Lihat $x^2 + b^2$. Bagian mana yang hilang?
misi: lima | Susun papan $(x + 5)^2$
misi: delapan | Pada $x^2 + b^2$, cari $b$ supaya bagian yang hilang luasnya $8x$
:::

:::alat selisih Potong pojoknya, lalu tempel
Persegi $b \times b$ dipotong dari pojok persegi $a \times a$.
misi: tempel | Potong, lalu tempelkan sampai menjadi persegi panjang
misi: sepuluh | Buat $10^2 - 3^2$ dan baca ukuran barunya
misi: balik | Cari $a$ dan $b$ supaya hasil tempelannya 12 kali 4
:::

## Kenapa begitu | Ada empat bilah dan empat pojok

:::svg gambar/bingkai-luas.svg
Luas bingkainya saja $4 \times 3x + 4 \times 9 = 12x + 36$. Hasilnya sama dengan $(x + 6)^2 - x^2$.
:::

## Rumus dan syaratnya | Tiga bentuk yang sering muncul

:::rumus Kuadrat dan selisih kuadrat
$$(a + b)^2 = a^2 + 2ab + b^2$$

$$(a - b)^2 = a^2 - 2ab + b^2$$

$$(a + b)(a - b) = a^2 - b^2$$

Yang ketiga hanya untuk pengurangan. $a^2 + b^2$ tidak bisa ditulis seperti itu.
:::

## Contoh bertahap | Dari kuadrat sampai hitung cepat

:::bertahap
### Kuadrat dengan tanda kurang
Jabarkan $(x - 6)^2$.
1. Di sini $a = x$ dan $b = 6$.
2. Suku tengahnya $-2 \times x \times 6 = -12x$.
3. $(x - 6)^2 = x^2 - 12x + 36$
### Tanpa mencari kedua bilangan
Diketahui $a + b = 9$ dan $ab = 14$. Berapa $a^2 + b^2$?
1. $(a + b)^2 = 9^2 =$ [[81]]
2. $2ab = 2 \times 14 =$ [[28]]
3. $a^2 + b^2 = 81 - 28 =$ [[53]]
### Giliranmu
Hitung $41 \times 39$ dengan selisih kuadrat.
jawab: 1.599
keliru: 1.601 | $(40 + 1)(40 - 1)$ sama dengan $40^2$ dikurangi $1^2$.
keliru: 1.600 | Masih dikurangi $1^2$.
bahas: $41 \times 39 = (40 + 1)(40 - 1) = 40^2 - 1^2 = 1.600 - 1 = 1.599$.
:::

## Jebakan umum | Suku tengah dan koefisien

:::jebakan
### Suku tengahnya hilang
salah: $(x + 4)^2 = x^2 + 16$
benar: $(x + 4)^2 = x^2 + 8x + 16$
Untuk $x = 1$: $5^2 = 25$, sedangkan $1 + 16 = 17$.
### Koefisiennya lupa dikuadratkan
salah: $(5x)^2 = 5x^2$
benar: $(5x)^2 = 25x^2$
$5x \times 5x = 25x^2$.
:::

## Cek | Uji pemahamanmu

:::cek
Hasil dari $(2x - 5)^2$ adalah …

- [ ] $4x^2 - 25$
- [ ] $4x^2 + 25$
- [x] $4x^2 - 20x + 25$
- [ ] $2x^2 - 20x + 25$

Petunjuk: Di sini $a = 2x$ dan $b = 5$.
Pembahasan: $(2x)^2 = 4x^2$, $2 \times 2x \times 5 = 20x$, dan $5^2 = 25$, jadi $4x^2 - 20x + 25$.
:::

:::cek
Hasil dari $(5a + 3)(5a - 3)$ adalah …

- [ ] $25a^2 + 9$
- [x] $25a^2 - 9$
- [ ] $5a^2 - 9$
- [ ] $25a^2 - 30a - 9$

Petunjuk: Suku tengahnya $-15a$ dan $+15a$.
Pembahasan: Suku tengahnya saling menghabiskan, jadi tinggal $(5a)^2 - 3^2 = 25a^2 - 9$.
:::

:::cek
Lukisan persegi bersisi $x$ cm diberi bingkai selebar 5 cm. Luas bingkainya saja, dalam cm², adalah …

- [ ] $20x$
- [ ] $10x + 25$
- [ ] $10x + 100$
- [x] $20x + 100$

Petunjuk: Sisi luarnya $x + 10$. Kurangi dengan luas lukisannya.
Pembahasan: $(x + 10)^2 - x^2 = x^2 + 20x + 100 - x^2 = 20x + 100$.
:::
