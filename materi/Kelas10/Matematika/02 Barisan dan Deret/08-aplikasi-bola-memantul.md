---
judul: Bola yang Memantul
soal: 14, 15
ringkas: Bola memantul tak terhitung banyaknya sebelum diam, tetapi seluruh lintasannya bisa dihitung dalam satu baris.
pola: matematika
sampul: gambar/bola-pantul.webp
skrip: barisan
---

## Teka-teki | Sejauh apa bola bergerak?

![Kedudukan bola tenis yang direkam berkali-kali; setiap lengkungan pantulannya lebih rendah](gambar/bola-pantul.webp)

Bola dijatuhkan dari ketinggian 5 m. Setiap pantulan mencapai 0,6 kali tinggi sebelumnya.

:::tanya
Berapa meter seluruh jarak naik dan turunnya sampai bola diam?
:::

## Cari polanya | Pisahkan turun dan naik

:::alat pantul Jatuhkan bolanya
Angka jingga adalah tinggi setiap pantulan.
misi: duapuluh | Jatuhkan dari 5 m dan buat lintasannya 20 m
misi: setengah | Coba bola yang memantul setengah tinggi sebelumnya
misi: jauh | Buat lintasan lebih dari 50 m
:::

## Kenapa begitu | Setiap pantulan dilewati dua kali

Turun pertama sejauh 5 m hanya terjadi sekali. Sesudah itu, setiap ketinggian dilewati dua kali: naik, lalu turun.

:::sisi
### Turun
$$5 + 3 + 1,8 + \dots = \frac{5}{1 - 0,6} = 12,5$$

Bola turun sejauh 12,5 m.
### Naik
$$3 + 1,8 + \dots = \frac{3}{1 - 0,6} = 7,5$$

Bola naik sejauh 7,5 m, yaitu 5 m lebih sedikit.
:::

Seluruhnya $12,5 + 7,5 = 20$ m.

## Rumus dan syaratnya | Tinggi dan panjang lintasan

:::rumus Bola memantul
$$h_n = h \times r^n$$
$$L = \frac{h}{1 - r} + \frac{hr}{1 - r}$$

$h$ tinggi awal, $h_n$ tinggi pantulan ke-$n$, dan $r$ perbandingan tingginya.
:::

Di sini pangkatnya $n$, bukan $n - 1$, karena pantulan pertama sudah dikali $r$ satu kali.

## Contoh bertahap | Turun dulu, lalu naik

:::bertahap
### Dari 6 meter
Bola dijatuhkan dari 6 m dan memantul $\frac23$ tinggi sebelumnya. Berapa panjang lintasannya?
1. Turun: $\dfrac{6}{1 - \frac23} = 6 \times 3 = 18$ m.
2. Naik: $18 - 6 = 12$ m.
3. Seluruhnya $18 + 12 = 30$ m.
### Pantulan keempat
Bola dijatuhkan dari 10 m dengan perbandingan 0,5.
1. Tinggi pantulan pertama [[5]] m.
2. Tinggi pantulan keempat $10 \times 0,5^4 =$ [[0,625]] m.
3. Seluruh lintasannya $20 + 10 =$ [[30]] m.
### Sampai pantulan ketiga saja
Bola dijatuhkan dari 4 m dengan perbandingan 0,5. Berapa jarak yang ditempuh sampai menyentuh tanah untuk ketiga kalinya?
jawab: 10
satuan: m
keliru: 12 | 12 m adalah seluruh lintasan sampai diam.
keliru: 7 | Setiap pantulan dilewati dua kali, naik dan turun.
bahas: $4 + 2 \times 2 + 2 \times 1 = 10$ m.
:::

## Jebakan umum | Yang terlewat dan yang berlebih

:::jebakan
### Hanya menghitung turunnya
salah: Lintasannya 12,5 m, yaitu $\frac{5}{1 - 0,6}$
benar: $L = 12,5 + 7,5 = 20$ m
### Tinggi awal dihitung dua kali
salah: Lintasannya 25 m, yaitu $2 \times 12,5$
benar: $L = 2 \times 12,5 - 5 = 20$ m
Bola dijatuhkan, jadi tidak pernah naik ke 5 m.
:::

## Cek | Uji pemahamanmu

:::cek
Bola dijatuhkan dari 9 m dan memantul $\frac13$ tinggi sebelumnya. Tinggi pantulan kedua adalah …

- [ ] 3 m
- [x] 1 m
- [ ] $\frac13$ m
- [ ] 6 m

Petunjuk: Pantulan kedua sudah dikali $\frac13$ dua kali.
Pembahasan: $9 \times \left(\frac13\right)^2 = 1$ m.
:::

:::cek
Bola dari ketinggian 9 m memantul $\frac13$ tinggi sebelumnya. Panjang seluruh lintasannya sampai diam adalah …

- [ ] 13,5 m
- [ ] 27 m
- [ ] 22,5 m
- [x] 18 m

Petunjuk: Hitung turunnya, lalu naiknya.
Pembahasan: Turun $\dfrac{9}{1 - \frac13} = 13,5$ m dan naik $13,5 - 9 = 4,5$ m. Seluruhnya 18 m.
:::

:::cek
Ayunan bergerak sejauh 120 cm, lalu setiap ayunan berikutnya 0,9 kali sebelumnya. Jarak seluruhnya sampai diam adalah …

- [ ] 2.400 cm
- [ ] 228 cm
- [x] 1.200 cm
- [ ] 2.280 cm

Petunjuk: Setiap ayunan hanya dihitung sekali.
Pembahasan: $\frac{120}{1 - 0,9} = 1.200$ cm. Di sini tidak ada naik dan turun yang dihitung terpisah.
:::
