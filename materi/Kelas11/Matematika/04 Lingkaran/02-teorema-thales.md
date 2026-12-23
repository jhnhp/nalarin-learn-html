---
judul: Teorema Thales
soal: 2 | 7
ringkas: Sudut keliling yang menghadap diameter selalu siku-siku. Dengan sebuah penggaris siku, pusat meja bundar bisa ditemukan.
pola: matematika
sampul: gambar/siku.webp
skrip: lingkaran
---

## Teka-teki | Penggaris siku di meja bundar

![Penggaris siku tukang di atas meja bundar. Sudutnya menempel di tepi meja, dan kedua lengannya memotong tepi itu di dua titik merah](gambar/siku.webp)

Sudut penggaris ini menempel di tepi meja. Kedua lengannya memotong tepi di dua titik merah.

:::tebak garis
Garis lurus yang menghubungkan kedua titik merah pasti melewati apa?
- * Titik pusat meja
- Titik di antara pusat dan tepi meja
- Tempatnya berubah-ubah, mengikuti letak penggaris
terbukti: Di mana pun penggarisnya, garis itu selalu lewat pusat.
meleset: Garis itu selalu lewat pusat, di mana pun penggarisnya diletakkan. Coba sendiri di bawah.
:::

## Cari polanya | Temukan pusat meja

:::alat pusat-meja Penggaris siku di tepi meja
Pindahkan atau putar penggarisnya. Sudutnya selalu menempel di tepi.
misi: garis | Tarik satu garis penghubung
misi: pusat | Temukan pusat meja dengan dua garis
:::

Satu garis pasti lewat pusat, tetapi letak pusatnya belum terlihat. Garis kedua menunjukkan tempatnya.

## Kenapa begitu | Setengah dari 180°

:::svg gambar/thales.svg
$OA = OB = OC$, jadi segitiga $AOC$ dan $BOC$ sama kaki.
:::

Jumlah semua sudut segitiga $ABC$ adalah $2a + 2b = 180^\circ$. Sudut di $C$ adalah $a + b$, jadi besarnya $90^\circ$.

Cara lain: diameter membuat sudut pusat $180^\circ$, dan sudut kelilingnya setengahnya.

## Rumus dan syaratnya | Berlaku bolak-balik

:::rumus Teorema Thales
Kalau $AB$ diameter dan $C$ titik lain pada lingkaran, maka

$$\angle ACB = 90^\circ$$

Sebaliknya, kalau $C$ pada lingkaran dan $\angle ACB = 90^\circ$, maka $AB$ diameter.
:::

Segitiganya siku-siku, jadi teorema Pythagoras berlaku: $AC^2 + BC^2 = AB^2$.

![Kapal melintas di dekat gugusan karang yang ditandai pelampung melingkar](gambar/karang.webp)

Bagaimana kalau $C$ tidak tepat pada lingkaran? Bayangkan dua mercusuar di ujung diameter sebuah daerah karang.

:::alat karang Menjauhi karang dengan membaca sudut
Nakhoda hanya mengukur sudut di antara cahaya $P$ dan $Q$.
misi: siku | Cari letak kapal dengan sudut tepat 90°
misi: tumpul | Buat sudutnya tumpul, lalu lihat letak kapalnya
misi: aman | Bawa kapal dari sisi kanan ke sisi kiri dengan sudut selalu di bawah 90°
:::

Di luar lingkaran sudutnya lancip, dan di dalam sudutnya tumpul.

## Contoh bertahap | Siku-siku dulu, lalu hitung

:::bertahap
### Mencari sisi
$AB$ diameter sepanjang 20 cm dan $C$ pada lingkaran. Kalau $AC = 12$ cm, berapa $BC$?
1. $AB$ diameter, jadi $\angle ACB = 90^\circ$ dan $AB$ sisi miringnya.
2. $BC^2 = 20^2 - 12^2 = 256$
3. $BC = 16$ cm
### Mencari sudut
$AB$ diameter, $C$ pada lingkaran, dan $\angle BAC = 28^\circ$. Berapa $\angle ABC$?
1. $\angle ACB =$ [[90|90°]] derajat.
2. $\angle ABC = 180^\circ - 90^\circ - 28^\circ =$ [[62|62°]] derajat.
### Yang diketahui jari-jari
Lingkaran berpusat $O$ berjari-jari 6,5 cm. $AB$ diameternya, $C$ pada lingkaran, dan $BC = 5$ cm. Berapa panjang $AC$?
jawab: 12
satuan: cm
keliru: 8 | Sisi dicari dengan Pythagoras, bukan dengan $13 - 5$.
keliru: 1,5 | Sisi miringnya diameter, yaitu 13 cm. Lalu pakai Pythagoras, bukan pengurangan.
bahas: $AB = 2 \times 6,5 = 13$ cm, jadi $AC = \sqrt{13^2 - 5^2} = 12$ cm.
:::

## Jebakan umum | Diameter atau tali busur biasa

:::jebakan
### Semua tali busur dianggap diameter
salah: $AC$ tali busur, jadi sudut di seberangnya $90^\circ$
benar: Sudutnya $90^\circ$ hanya kalau tali busur itu lewat pusat
### Siku-sikunya di ujung diameter
salah: $AB$ diameter, jadi $\angle ABC = 90^\circ$
benar: $\angle ACB = 90^\circ$
Siku-sikunya di titik ketiga, tepat di seberang diameter.
:::

## Cek | Uji pemahamanmu

:::cek
$PQ$ diameter sebuah lingkaran dan $R$ titik lain pada lingkaran itu. Kalau $\angle PQR = 37^\circ$, besar $\angle QPR$ adalah …

- [ ] $37^\circ$
- [ ] $143^\circ$
- [x] $53^\circ$
- [ ] $74^\circ$

Petunjuk: Berapa sudut di $R$?
Pembahasan: $\angle PRQ = 90^\circ$, jadi sisanya $180^\circ - 90^\circ - 37^\circ = 53^\circ$.
:::

:::cek
Titik $C$ terletak pada lingkaran dengan diameter $AB = 34$ cm. Kalau $BC = 16$ cm, panjang $AC$ adalah …

- [x] 30 cm
- [ ] 18 cm
- [ ] 50 cm
- [ ] 37,6 cm

Petunjuk: Sisi mana yang di seberang sudut siku-siku?
Pembahasan: $AB$ sisi miringnya, jadi $AC = \sqrt{34^2 - 16^2} = 30$ cm. Hasil 37,6 cm lebih panjang daripada diameter, jadi tidak mungkin.
:::

:::cek
Dari titik $C$, kedua ujung diameter $AB$ terlihat dengan sudut $97^\circ$. Letak $C$ adalah …

- [ ] di luar lingkaran
- [ ] tepat pada lingkaran
- [ ] tidak bisa ditentukan
- [x] di dalam lingkaran

Petunjuk: Ingat kapal yang terlalu dekat dengan karang.
Pembahasan: Tepat pada lingkaran sudutnya $90^\circ$. Sudut yang lebih besar berarti $C$ lebih dekat ke diameternya, yaitu di dalam lingkaran.
:::
