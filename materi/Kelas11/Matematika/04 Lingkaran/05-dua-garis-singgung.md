---
judul: Dua Garis Singgung dari Satu Titik
soal: 10, 16, 18 | | 16
ringkas: Dari satu titik di luar lingkaran selalu ada dua garis singgung, dan panjangnya sama.
pola: matematika
sampul: gambar/satelit.webp
skrip: lingkaran
---

## Teka-teki | Bumi dari satelit

![Satelit melayang di dekat Bumi dengan latar langit berbintang](gambar/satelit.webp)

Makin jauh sebuah satelit, makin luas permukaan Bumi yang dilihatnya.

:::tebak setengah
Kalau cukup jauh, bisakah satelit melihat tepat setengah permukaan Bumi?
- Bisa, bahkan lebih dari setengah
- Bisa, tepat setengah
- * Tidak pernah sampai setengah
terbukti: Kedua garis pandangnya bertemu di satelit, jadi tidak pernah sejajar.
meleset: Tidak pernah. Untuk tepat setengah, kedua garis pandangnya harus sejajar, padahal keduanya bertemu di satelit.
:::

## Cari polanya | Jauhkan satelitnya

:::alat satelit Garis pandang yang menyinggung Bumi
Bagian yang terlihat dibatasi dua garis singgung, $PA$ dan $PB$.
misi: enampuluh | Buat sudut di satelit 60°
misi: geostasioner | Naik ke orbit geostasioner, 6,6 kali jari-jari Bumi dari pusatnya
misi: terjauh | Naik setinggi mungkin. Apakah sudut di pusat mencapai 180°?
:::

Sudut di satelit dan sudut di pusat Bumi selalu berjumlah $180^\circ$. Jarak orbit geostasioner itu dari [NASA](https://science.nasa.gov/earth/earth-observatory/catalog-of-earth-satellite-orbits/): 42.164 km dari pusat Bumi.

## Kenapa begitu | Dua segitiga yang sama persis

:::svg gambar/layang-layang.svg
$OAPB$ berbentuk layang-layang.
:::

Segitiga $OAP$ dan $OBP$ sama-sama siku-siku. Sisi miringnya sama, yaitu $OP$, dan masing-masing punya sisi $r$. Jadi keduanya sama persis, dan $PA = PB$.

Jumlah sudut segi empat $OAPB$ adalah $360^\circ$. Dua sudutnya siku-siku, jadi dua sudut lainnya berjumlah $180^\circ$.

## Rumus dan syaratnya | Layang-layang garis singgung

:::rumus Kalau PA dan PB menyinggung lingkaran
$$PA = PB$$
$$\angle APB + \angle AOB = 180^\circ$$
$$\text{luas } OAPB = r \times PA$$

Garis $OP$ membagi dua kedua sudut itu sama besar.
:::

## Contoh bertahap | Mulai dari dua siku-siku

:::bertahap
### Sudut di antara garis singgung
$PA$ dan $PB$ menyinggung lingkaran berpusat $O$, dan $\angle AOB = 128^\circ$. Berapa $\angle APB$?
1. Sudut $OAP$ dan $OBP$ masing-masing $90^\circ$.
2. Kedua sudut lainnya berjumlah $360^\circ - 180^\circ = 180^\circ$.
3. $\angle APB = 180^\circ - 128^\circ = 52^\circ$
### Sampai ke sudut keliling
$PA$ dan $PB$ menyinggung lingkaran dan $\angle APB = 64^\circ$. Titik $C$ di busur besar $AB$. Berapa $\angle ACB$?
1. $\angle AOB = 180^\circ - 64^\circ =$ [[116|116°]] derajat.
2. $\angle ACB = \frac12 \times 116^\circ =$ [[58|58°]] derajat.
### Luas layang-layang
$PA$ dan $PB$ menyinggung lingkaran berpusat $O$ dan berjari-jari 6 cm. Kalau $OP = 10$ cm, berapa luas $OAPB$?
jawab: 48
satuan: cm²
keliru: 24 | Itu luas satu segitiga. Layang-layangnya terdiri atas dua segitiga.
keliru: 60 | $OP$ sisi miring, bukan sisi siku-siku. Cari $PA$ dulu.
bahas: $PA = \sqrt{10^2 - 6^2} = 8$ cm, jadi luasnya $6 \times 8 = 48$ cm².
:::

## Jebakan umum | Letak siku-sikunya

:::jebakan
### Siku-siku dengan tali busur
salah: $\angle PAB = 90^\circ$
benar: $\angle PAO = 90^\circ$
Garis singgung tegak lurus dengan jari-jari, bukan dengan tali busur $AB$.
### Sudut di P disamakan dengan sudut pusat
salah: $\angle AOB = 128^\circ$, jadi $\angle APB = 128^\circ$
benar: $\angle APB = 180^\circ - 128^\circ = 52^\circ$
:::

## Cek | Uji pemahamanmu

:::cek
$PA$ dan $PB$ menyinggung sebuah lingkaran di $A$ dan $B$. Kalau $\angle APB = 70^\circ$, besar $\angle PAB$ adalah …

- [x] $55^\circ$
- [ ] $90^\circ$
- [ ] $35^\circ$
- [ ] $110^\circ$

Petunjuk: $PA = PB$, jadi segitiga $PAB$ sama kaki.
Pembahasan: Kedua sudut alasnya $\frac{180^\circ - 70^\circ}{2} = 55^\circ$. Sudut $90^\circ$ ada di antara $PA$ dan jari-jari $OA$.
:::

:::cek
Dari titik $P$ ditarik dua garis singgung $PA = (3x - 4)$ cm dan $PB = (x + 10)$ cm. Panjang $PA$ adalah …

- [ ] 7 cm
- [ ] 10 cm
- [ ] 14 cm
- [x] 17 cm

Petunjuk: Samakan kedua panjangnya, lalu masukkan nilai $x$.
Pembahasan: $3x - 4 = x + 10$ memberi $x = 7$, jadi $PA = 3 \times 7 - 4 = 17$ cm. Angka 7 baru nilai $x$.
:::

:::cek
$PA$ dan $PB$ menyinggung lingkaran berpusat $O$ dan berjari-jari 5 cm. Kalau $PA = 12$ cm, keliling $OAPB$ adalah …

- [ ] 17 cm
- [x] 34 cm
- [ ] 26 cm
- [ ] 60 cm

Petunjuk: Sebutkan panjang keempat sisinya.
Pembahasan: Sisinya 5, 12, 12, dan 5 cm, jadi kelilingnya 34 cm. Angka 60 adalah luasnya.
:::
