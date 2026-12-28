---
judul: Memeriksa Sudut dengan Meteran
soal: 4
ringkas: Dari panjang ketiga sisinya, kamu bisa tahu sebuah segitiga lancip, siku-siku, atau tumpul.
pola: matematika
sampul: gambar/buka-bingkai.webp
skrip: segitiga
---
## Teka-teki | Bingkai mana yang siku?

![Dua bingkai kayu bersandar di dinding, yang kanan agak miring, dan meteran di lantai](gambar/buka-bingkai.webp)

Panjang papan kedua bingkai ini sama. Tukangnya hanya membawa meteran.

:::tebak ukur
Apa yang perlu diukur untuk memastikan sudut bingkainya 90°?
- Keliling bingkainya
- * Diagonalnya
- Tebal papannya
terbukti: Kelilingnya sama walau bingkainya miring. Panjang diagonalnya berubah.
meleset: Ukuran itu tetap sama walau bingkainya miring. Yang berubah adalah panjang diagonalnya.
:::

## Cari polanya | Panjangkan satu sisi

:::alat sudut Sisi 9 dan 12
Dua sisi ini panjangnya tetap. Ubah sisi $c$, lalu bandingkan kedua batang di bawah gambar.
misi: siku | Buat sudutnya tepat 90°
misi: lancip | Buat $c$ paling panjang 6
misi: tumpul | Buat $c$ paling pendek 18
:::

## Kenapa begitu | Sisi di depan sudut ikut membuka

:::svg gambar/tiga-jenis.svg
Makin lebar sudutnya, makin panjang sisi di depannya.
:::

Dengan dua sisi tetap, setiap panjang $c$ hanya cocok dengan satu ukuran sudut. Sudut 90° menghasilkan $c^2 = a^2 + b^2$. Jadi kalau persamaan itu terpenuhi, sudutnya pasti 90°. Inilah kebalikan Teorema Pythagoras.

## Rumus dan syaratnya | Bandingkan dengan kuadrat terbesar

:::rumus Menentukan jenis segitiga
Dengan $c$ sisi **terpanjang**:
- $c^2 < a^2 + b^2$: segitiga lancip
- $c^2 = a^2 + b^2$: segitiga siku-siku
- $c^2 > a^2 + b^2$: segitiga tumpul
:::

Periksa dulu apakah sisinya bisa membentuk segitiga. Jumlah dua sisi terpendek harus lebih besar daripada sisi terpanjang.

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Membandingkan kuadrat
Segitiga dengan sisi 8, 9, dan 12 termasuk jenis apa?
1. Sisi terpanjang 12, jadi $c^2 = 144$.
2. $8^2 + 9^2 = 64 + 81 = 145$
3. $144 < 145$, jadi segitiganya lancip. Sudut terbesarnya sedikit di bawah 90°.
### Memeriksa sisi lain
Bagaimana dengan sisi 10, 11, dan 15?
1. $c^2 = 15^2 =$ [[225]]
2. $10^2 + 11^2 =$ [[221]]
3. Kuadrat terbesarnya lebih besar [[4]], jadi segitiganya tumpul.
### Giliranmu
Bingkai jendela lebarnya 48 cm dan tingginya 20 cm. Berapa panjang diagonal yang membuktikan sudutnya 90°?
jawab: 52
satuan: cm
keliru: 68 | Itu jumlah lebar dan tinggi. Jumlahkan kuadratnya.
keliru: 43,6 | Kamu mengurangkan. Diagonal adalah sisi terpanjang.
keliru: 2704 | Itu kuadrat diagonalnya. Ambil akarnya.
bahas: $\sqrt{48^2 + 20^2} = \sqrt{2.304 + 400} = \sqrt{2.704} = 52$ cm.
:::

## Jebakan umum | Pilih sisi terpanjang dulu

:::jebakan
### Salah memilih c
salah: Untuk sisi 12, 9, 8, bandingkan $8^2$ dengan $12^2 + 9^2$
benar: Bandingkan $12^2$ dengan $9^2 + 8^2$
Urutan penulisannya bisa apa saja. Carilah yang terpanjang.
### Tertukar tanda
salah: $c^2$ lebih besar berarti segitiga lancip
benar: $c^2$ lebih besar berarti segitiga tumpul
Bayangkan sudutnya dibuka. Sisi di depannya memanjang.
:::

## Cek | Uji pemahamanmu

:::cek
Segitiga dengan sisi 6 cm, 9 cm, dan 10 cm termasuk segitiga …

- [ ] siku-siku
- [x] lancip
- [ ] tumpul
- [ ] tidak bisa dibentuk

Petunjuk: Bandingkan $10^2$ dengan $6^2 + 9^2$.
Pembahasan: $100 < 36 + 81 = 117$, jadi segitiganya lancip.
:::

:::cek
Sisi sebuah segitiga $\sqrt{2}$, $\sqrt{3}$, dan $\sqrt{5}$. Segitiga itu …

- [ ] lancip, karena sisinya bukan bilangan bulat
- [ ] tumpul, karena $\sqrt{5}$ paling besar
- [x] siku-siku, karena $2 + 3 = 5$
- [ ] tidak bisa dibentuk

Petunjuk: Kuadrat dari $\sqrt{2}$ adalah 2.
Pembahasan: Kuadrat sisinya 2, 3, dan 5. Karena $2 + 3 = 5$, segitiganya siku-siku.
:::

:::cek
Lebar pintu lemari 45 cm dan tingginya 60 cm. Diagonal yang terukur 77 cm. Sudut di depan diagonal itu …

- [x] lebih dari 90°
- [ ] tepat 90°
- [ ] kurang dari 90°
- [ ] 60°

Petunjuk: Hitung diagonal yang seharusnya.
Pembahasan: Kalau siku-siku, diagonalnya $\sqrt{45^2 + 60^2} = 75$ cm. Diagonal aslinya lebih panjang, jadi sudutnya lebih dari 90°.
:::
