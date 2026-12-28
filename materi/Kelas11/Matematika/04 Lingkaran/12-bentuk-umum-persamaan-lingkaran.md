---
judul: Bentuk Umum Persamaan Lingkaran
soal: | 4, 9, 13 | 7, 9
ringkas: Pusat dan jari-jari tersembunyi di balik koefisiennya. Lengkapkan kuadratnya untuk menemukannya.
pola: matematika
sampul: gambar/bor.webp
skrip: lingkaran
---

## Teka-teki | Lubang dari sebuah persamaan

![Mata bor di atas pelat logam yang sudah punya beberapa lubang bundar. Serpihan logam berserakan di dekatnya](gambar/bor.webp)

Andaikan mesin bor ini diperintah dengan sebuah persamaan:

$$x^2 + y^2 - 6x - 4y + 9 = 0$$

:::tebak pusat
Di mana pusat lubangnya?
- $(6, 4)$
- $(-3, -2)$
- * $(3, 2)$
terbukti: Ambil setengah koefisiennya, lalu balik tandanya.
meleset: Pusatnya $(3, 2)$, yaitu setengah koefisien $x$ dan $y$ dengan tanda dibalik.
:::

## Cari polanya | Ubah ketiga bilangannya

:::alat bentuk-umum Satu persamaan, satu lubang
Lubang yang diminta bertanda jingga, berpusat di $(3, 2)$ dan berjari-jari 2.
misi: cocok | Buat lingkaran birunya tepat di lubang yang diminta
misi: titik | Buat lingkarannya menyusut menjadi satu titik
misi: hilang | Buat lingkarannya hilang
:::

## Kenapa begitu | Kuadratnya dilengkapkan

Kumpulkan suku $x$ dan suku $y$, lalu [lengkapkan kuadratnya](/Kelas10/Matematika/05 Persamaan dan Fungsi Kuadrat#melengkapkan-kuadrat-sempurna). Di sini $9$ dan $4$ ditambahkan ke kedua ruas.

$$x^2 - 6x + y^2 - 4y = -9$$
$$(x - 3)^2 + (y - 2)^2 = -9 + 9 + 4$$
$$(x - 3)^2 + (y - 2)^2 = 4$$

## Rumus dan syaratnya | Baca dari koefisiennya

:::rumus Bentuk umum persamaan lingkaran
$$x^2 + y^2 + Ax + By + C = 0$$
$$\text{pusat} = \left(-\frac{A}{2}, -\frac{B}{2}\right)$$
$$r^2 = \left(\frac{A}{2}\right)^2 + \left(\frac{B}{2}\right)^2 - C$$
:::

| Nilai $r^2$ | Bentuknya |
|---|---|
| Positif | lingkaran |
| Nol | satu titik |
| Negatif | tidak ada titiknya |

## Contoh bertahap | Rapikan, lalu baca

:::bertahap
### Pusat dan jari-jari
Cari pusat dan jari-jari $x^2 + y^2 + 4x - 8y + 4 = 0$.
1. Setengah koefisiennya $2$ dan $-4$. Balik tandanya, jadi pusatnya $(-2, 4)$.
2. $r^2 = 2^2 + (-4)^2 - 4 = 16$
3. $r = 4$
### Koefisien kuadratnya bukan 1
Cari pusat dan jari-jari $3x^2 + 3y^2 + 6x - 24y + 24 = 0$.
1. Bagi semua suku dengan 3: $x^2 + y^2 + 2x - 8y + 8 = 0$.
2. Pusatnya $x =$ [[-1]] dan $y =$ [[4]].
3. $r^2 = 1 + 16 - 8 =$ [[9]], jadi $r =$ [[3]].
### Mencari suku yang hilang
Lingkaran $x^2 + y^2 - 10x + 2y + C = 0$ berjari-jari 4. Berapa $C$?
jawab: 10
keliru: 22 | Yang masuk ke rumus $r^2$, yaitu 16, bukan 4.
keliru: -10 | Tandanya terbalik. Coba masukkan lagi ke rumus $r^2$.
bahas: $r^2 = 25 + 1 - C = 16$, jadi $C = 10$.
:::

## Jebakan umum | Tanda dan koefisien

:::jebakan
### Tandanya tidak dibalik
salah: $x^2 + y^2 + 4x - 8y + 4 = 0$ berpusat di $(2, -4)$
benar: Pusatnya $(-2, 4)$
### Lupa membagi koefisien kuadratnya
salah: $2x^2 + 2y^2 - 8x = 0$ berpusat di $(4, 0)$
benar: Dibagi 2 menjadi $x^2 + y^2 - 4x = 0$, jadi pusatnya $(2, 0)$
:::

## Cek | Uji pemahamanmu

:::cek
Pusat dan jari-jari $x^2 + y^2 - 2x + 10y + 1 = 0$ adalah …

- [ ] $(-1, 5)$ dan 5
- [ ] $(1, -5)$ dan 25
- [ ] $(2, -10)$ dan 5
- [x] $(1, -5)$ dan 5

Petunjuk: Ambil setengah dari $-2$ dan $10$, lalu balik tandanya.
Pembahasan: Pusatnya $(1, -5)$ dan $r^2 = 1 + 25 - 1 = 25$, jadi $r = 5$.
:::

:::cek
Persamaan $x^2 + y^2 + 8x - 6y + 30 = 0$ menghasilkan …

- [ ] sebuah lingkaran
- [x] tidak satu titik pun
- [ ] tepat satu titik
- [ ] sebuah garis

Petunjuk: Hitung $r^2$ dulu.
Pembahasan: $r^2 = 16 + 9 - 30 = -5$. Kuadrat jari-jari tidak mungkin negatif.
:::

:::cek
Lingkaran $x^2 + y^2 - 12x + 4y + C = 0$ menyinggung sumbu $x$. Nilai $C$ adalah …

- [ ] 0
- [ ] 4
- [x] 36
- [ ] 40

Petunjuk: Cari pusatnya. Jaraknya ke sumbu $x$ sama dengan $r$.
Pembahasan: Pusatnya $(6, -2)$, jadi $r = 2$. Dari $36 + 4 - C = 4$ didapat $C = 36$.
:::
