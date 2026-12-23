---
judul: Sudut Istimewa
soal: 2, 3, 6
ringkas: Belah persegi dan segitiga sama sisi menjadi dua. Tiga sudut penting langsung punya nilai yang pasti, tanpa kalkulator.
pola: matematika
sampul: gambar/kertas-lipat.webp
skrip: trigonometri
---

## Teka-teki | Dua kertas, dua guntingan

![Kertas persegi yang dipotong pada diagonalnya, dan kertas segitiga sama sisi yang dipotong tepat di tengah](gambar/kertas-lipat.webp)

Kertas biru semula persegi, dan kertas jingga semula segitiga sama sisi. Masing-masing dipotong lurus satu kali.

:::tebak potongan
Sudut lancip apa saja yang muncul di potongannya?
- * 45° di biru, 30° dan 60° di jingga
- 45° di keduanya
- 30° di biru, 45° di jingga
terbukti: Sudut 90° dan sudut 60° masing-masing terbelah dua.
meleset: Sudut 90° persegi terbelah menjadi 45°. Sudut 60° segitiga sama sisi terbelah menjadi 30°, dan sudut 60° lainnya tetap utuh.
:::

## Cari polanya | Belah dan ukur

:::alat belah Belah bangunnya
Sisi yang baru dihitung dengan Pythagoras.
misi: persegi | Belah persegi pada diagonalnya
misi: segitiga | Belah segitiga sama sisi tepat di tengah
:::

## Kenapa begitu | Sisinya tidak perlu diukur

Kedua segitiga itu punya sisi yang pasti, yaitu $1, 1, \sqrt2$ dan $1, \sqrt3, 2$. Semua segitiga dengan sudut yang sama sebangun, jadi nilainya berlaku untuk ukuran berapa pun.

Pecahan seperti $\frac{1}{\sqrt2}$ biasanya ditulis $\frac12\sqrt2$, supaya tidak ada akar di penyebut.

$$\frac{1}{\sqrt2} = \frac{1}{\sqrt2} \times \frac{\sqrt2}{\sqrt2} = \frac12\sqrt2$$

## Rumus dan syaratnya | Lima sudut yang sering muncul

| $\theta$ | sin | cos | tan |
|:--:|:--:|:--:|:--:|
| 0° | 0 | 1 | 0 |
| 30° | $\frac12$ | $\frac12\sqrt3$ | $\frac13\sqrt3$ |
| 45° | $\frac12\sqrt2$ | $\frac12\sqrt2$ | 1 |
| 60° | $\frac12\sqrt3$ | $\frac12$ | $\sqrt3$ |
| 90° | 1 | 0 | tidak ada |

Kolom kosinus adalah kolom sinus yang dibaca dari bawah. Sebabnya, sisi depan sudut 30° adalah sisi samping sudut 60°.

$$\sin\theta = \cos(90^\circ - \theta)$$

:::alat istimewa Isi tabelnya
misi: habis | Isi kesembilan kotaknya
misi: bersih | Isi semuanya tanpa salah
:::

## Contoh bertahap | Ganti dulu, baru hitung

:::bertahap
### Menjumlahkan
Hitung $\tan 60^\circ + 2\sin 60^\circ$.
1. $\tan 60^\circ = \sqrt3$ dan $\sin 60^\circ = \frac12\sqrt3$.
2. $\sqrt3 + 2 \times \frac12\sqrt3 = 2\sqrt3$
### Mengalikan
Hitung $4\cos 30^\circ \times \tan 30^\circ$.
1. $4\cos 30^\circ = 4 \times \frac12\sqrt3 = 2\sqrt3$
2. $\tan 30^\circ = \frac13\sqrt3$
3. Akarnya dikalikan dulu: $\sqrt3 \times \sqrt3 =$ [[3]].
4. Hasilnya $2 \times \frac13 \times 3 =$ [[2]].
### Dengan kuadrat
Bentuk $\sin^2 60^\circ$ berarti $(\sin 60^\circ)^2$. Berapa nilai $\sin^2 60^\circ - \cos^2 60^\circ$?
jawab: 0,5|1/2
keliru: 1 | Itu hasil penjumlahannya. Yang diminta selisihnya.
keliru: 0,366 | Kuadratkan dulu masing-masing nilainya, baru dikurangkan.
bahas: $\left(\frac12\sqrt3\right)^2 = \frac34$ dan $\left(\frac12\right)^2 = \frac14$. Selisihnya $\frac34 - \frac14 = \frac12$.
:::

## Jebakan umum | Yang sering tertukar

:::jebakan
### Sinus 30° dan 60°
salah: $\sin 30^\circ = \frac12\sqrt3$
benar: $\sin 30^\circ = \frac12$
Di segitiga $1, \sqrt3, 2$, sudut terkecil menghadap sisi terpendek.
### Mengalikan akar
salah: $\frac12\sqrt3 \times \frac12\sqrt3 = \frac14\sqrt3$
benar: $\frac12\sqrt3 \times \frac12\sqrt3 = \frac34$
:::

:::info Catatan buku
Buku halaman 79 menulis tangen 30° sebesar 0,57 dari pengukuran bayangan. Nilai pastinya $\frac13\sqrt3 = 0,5773\ldots$, jadi pembulatannya 0,58.
:::

## Cek | Uji pemahamanmu

:::cek
Nilai $\cos 45^\circ \times \sin 45^\circ$ adalah …

- [ ] $\frac14$
- [x] $\frac12$
- [ ] $\sqrt2$
- [ ] 1

Petunjuk: Keduanya $\frac12\sqrt2$, dan $\sqrt2 \times \sqrt2 = 2$.
Pembahasan: $\frac12\sqrt2 \times \frac12\sqrt2 = \frac14 \times 2 = \frac12$.
:::

:::cek
Nilai $\tan 45^\circ + \cos 0^\circ$ adalah …

- [ ] 0
- [ ] 1
- [ ] $\sqrt2$
- [x] 2

Petunjuk: Saat sudutnya 0°, sisi samping berimpit dengan sisi miring.
Pembahasan: $\tan 45^\circ = 1$ dan $\cos 0^\circ = 1$, jadi jumlahnya 2.
:::

:::cek
Kalau $\sin 20^\circ \approx 0,342$, maka $\cos 70^\circ$ sekitar …

- [x] 0,342
- [ ] 0,658
- [ ] 0,940
- [ ] 0,684

Petunjuk: Berapa $90^\circ - 70^\circ$?
Pembahasan: $\cos 70^\circ = \sin(90^\circ - 70^\circ) = \sin 20^\circ$. Angka 0,658 berasal dari $1 - 0,342$.
:::
