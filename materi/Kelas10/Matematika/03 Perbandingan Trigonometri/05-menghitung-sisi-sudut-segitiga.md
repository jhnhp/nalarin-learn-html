---
judul: Mencari Sisi dan Sudut
soal: 7, 8, 9, 14, 19, 20
ringkas: Satu sudut dan satu sisi sudah cukup untuk menghitung sisi lainnya, termasuk tinggi layang-layang yang tidak bisa diukur.
pola: matematika
sampul: gambar/layang-layang.webp
skrip: trigonometri
---

## Teka-teki | Setinggi apa layang-layang ini?

![Anak memegang benang layang-layang yang terbang di atas padang rumput](gambar/layang-layang.webp)

Kamu tahu panjang benangnya dan besar sudutnya terhadap tanah. Anggap benangnya lurus.

:::tebak layang
Perbandingan mana yang menghubungkan tinggi dengan panjang benang?
- * Sinus
- Kosinus
- Tangen
terbukti: Tingginya sisi depan, benangnya sisi miring.
meleset: Dari sudut di tanah, tingginya sisi depan dan benangnya sisi miring. Depan dibagi miring adalah sinus.
:::

## Cari polanya | Ulur benangnya

:::alat terbang Atur benang dan sudutnya
misi: tinggi | Terbangkan lebih tinggi dari 55 m
misi: dekat | Buat jarak mendatarnya tepat 20 m
misi: rendah | Buat tingginya tepat 20 m
:::

## Kenapa begitu | Hasil baginya sudah diketahui

Kalau sudutnya diketahui, sinusnya juga diketahui. Jadi persamaannya tinggal punya satu yang belum diketahui.

$$\sin 40^\circ = \frac{\text{tinggi}}{45}$$
$$\text{tinggi} = 45 \times \sin 40^\circ$$

## Rumus dan syaratnya | Pilih dari dua sisi

Tandai dua sisi yang terlibat: yang diketahui dan yang dicari.

:::alur Memilih perbandingan
Tandai sudutnya, lalu beri nama sisinya
**Sisi mana yang tidak terlibat?**
- Samping tidak terlibat: pakai sinus
- Depan tidak terlibat: pakai kosinus
- Miring tidak terlibat: pakai tangen
:::

:::tips Kalau yang dicari ada di penyebut
Tukar tempatnya dengan hasil baginya. Dari $\sin\theta = \frac{t}{p}$ didapat $p = \frac{t}{\sin\theta}$.
:::

Kalau yang dicari sudutnya, baca tabel sudut istimewa dari belakang. Untuk nilai lain, pakai tombol $\sin^{-1}$, $\cos^{-1}$, atau $\tan^{-1}$ di kalkulator.

:::alat tangga Tangga 5 meter
Sandaran yang dianjurkan membentuk sudut 75° dengan tanah.
misi: aman | Sandarkan tangganya dengan sudut 75°
misi: empat | Capai tepat 4 m
:::

## Contoh bertahap | Dikali, dibagi, lalu mencari sudut

:::bertahap
### Yang dicari di pembilang
Kawat penahan sepanjang 12 m terpasang dari puncak tiang ke tanah dan membentuk sudut 45° dengan tanah. Berapa tinggi tiangnya?
1. Tinggi tiang sisi depan, kawat sisi miring. Pakai sinus.
2. $\sin 45^\circ = \frac{t}{12}$
3. $t = 12 \times \frac12\sqrt2 = 6\sqrt2$, atau kira-kira 8,5 m.
### Yang dicari di penyebut
Sebuah jalan setapak naik dengan sudut 10° sampai 4 m lebih tinggi. Diketahui $\sin 10^\circ \approx 0,1736$ dan $\tan 10^\circ \approx 0,1763$. Bulatkan ke satu desimal.
1. Jarak mendatarnya memakai [[tangen|tan|tan 10°]]: $4 : 0,1763 \approx$ [[22,7]] m.
2. Panjang jalannya memakai [[sinus|sin|sin 10°]]: $4 : 0,1736 \approx$ [[23,0]] m.
3. Keduanya hampir sama, karena sudutnya kecil.
### Mencari sudutnya
Segitiga siku-siku punya sisi samping 7 cm dan sisi miring 14 cm. Berapa derajat sudutnya?
jawab: 60
satuan: °
keliru: 30 | Sisi samping dibagi sisi miring adalah kosinus, bukan sinus.
keliru: 0,5 | Itu nilai kosinusnya. Sudut berapa yang kosinusnya $\frac12$?
bahas: $\cos\theta = \frac{7}{14} = \frac12$, jadi $\theta = 60^\circ$.
:::

## Jebakan umum | Dikali atau dibagi

:::jebakan
### Selalu dikali
salah: Panjang jalan $= 4 \times \sin 10^\circ$
benar: Panjang jalan $= 4 : \sin 10^\circ$
Periksa dengan akal sehat: sisi miring harus lebih panjang daripada tingginya.
### Kalkulator dalam mode radian
salah: $\sin 30$ di kalkulator menghasilkan $-0,988$, jadi rumusnya keliru
benar: Kalkulatornya memakai radian. Ubah ke mode DEG
Uji dulu dengan $\sin 30^\circ$. Hasilnya harus 0,5.
:::

## Cek | Uji pemahamanmu

:::cek
Kayu penopang sepanjang 8 m membentuk sudut 30° dengan tanah. Jarak mendatar antara kedua ujungnya adalah …

- [ ] 4 m
- [ ] $4\sqrt2$ m
- [x] $4\sqrt3$ m
- [ ] $16$ m

Petunjuk: Yang ditanyakan sisi samping, dan yang diketahui sisi miring.
Pembahasan: $8 \times \cos 30^\circ = 8 \times \frac12\sqrt3 = 4\sqrt3$. Jawaban 4 m adalah tingginya.
:::

:::cek
Di segitiga siku-siku, sisi depan sudut $\theta$ 5 cm dan sisi sampingnya $5\sqrt3$ cm. Besar $\theta$ adalah …

- [x] 30°
- [ ] 45°
- [ ] 60°
- [ ] 90°

Petunjuk: Hitung tangennya dan hilangkan akar di penyebut.
Pembahasan: $\tan\theta = \frac{5}{5\sqrt3} = \frac13\sqrt3$, jadi $\theta = 30^\circ$.
:::

:::cek
Eskalator naik 5 m dengan sudut 30°. Panjang eskalatornya adalah …

- [ ] 2,5 m
- [ ] $5\sqrt3$ m
- [ ] 7,5 m
- [x] 10 m

Petunjuk: Tinggi adalah sisi depan. Yang dicari sisi miring.
Pembahasan: $5 : \sin 30^\circ = 5 : \frac12 = 10$ m. Angka 2,5 muncul kalau dikalikan, padahal eskalator tidak mungkin lebih pendek daripada tingginya.
:::
