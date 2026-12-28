---
judul: Sudut Dalam dan Luar Segitiga
soal: 4, 13
ringkas: Sobek ketiga sudut segitiga dan jajarkan. Hasilnya selalu sama, apa pun bentuk segitiganya.
pola: matematika
sampul: gambar/sudut-disobek.webp
skrip: sudut
---

## Teka-teki | Tiga sudut, satu garis

![Segitiga kertas dengan tiga sudut berwarna, dan ketiga sudut itu disobek lalu dijajarkan di tepi penggaris](gambar/sudut-disobek.webp)

Ketiga sudut segitiga ini disobek, lalu dijajarkan. Tepinya lurus mengikuti penggaris.

:::tebak sobek-segitiga
Kalau segitiganya jauh lebih runcing, apakah tepinya masih lurus?
- * ya, selalu lurus
- hanya kalau segitiganya sama sisi
- hanya kalau segitiganya punya sudut siku-siku
terbukti: Jumlah ketiga sudut segitiga selalu 180°.
meleset: Coba dengan segitiga apa pun di bawah. Jumlahnya selalu 180°.
:::

## Cari polanya | Ubah segitiganya, sobek lagi

:::alat sobek Sobek dan susun
Seret titik C untuk mengubah bentuknya, lalu geser sobekannya.
misi: dalam | Susun ketiga sudut menjadi garis lurus
misi: tumpul | Ulangi dengan segitiga yang punya sudut tumpul
misi: luar | Pilih Sudut luar, lalu tutup sudut luar di B dengan dua sudut lainnya
:::

## Kenapa begitu | Garis sejajar menjawabnya

:::svg gambar/bukti-segitiga.svg
Garis putus-putus lewat C dan sejajar AB. Warna yang sama berarti sudutnya sama besar.
:::

Dua sudut biru dalam berseberangan, begitu juga dua sudut hijau. Di titik C, ketiga warna berjajar pada satu garis lurus. Jadi jumlahnya 180°.

## Rumus dan syaratnya | Dalam dan luar

:::rumus Sudut segitiga
$$\angle A + \angle B + \angle C = 180^\circ$$
$$\text{sudut luar di } B = \angle A + \angle C$$
:::

**Sudut luar** terbentuk kalau salah satu sisi diperpanjang. Ia berpelurus dengan sudut dalam di sebelahnya. Karena itu besarnya sama dengan jumlah dua sudut dalam yang lain.

## Contoh bertahap | Mencari sudut segitiga

:::bertahap
### Dua sudut diketahui
Dua sudut sebuah segitiga 48° dan 67°. Berapa sudut ketiganya?
1. Jumlah yang sudah diketahui: $48 + 67 = 115$.
2. Sisanya $180 - 115 = 65$ derajat.
### Sudutnya memakai huruf
Sudut sebuah segitiga adalah $x$, $x + 20$, dan $2x$ derajat. Berapa sudut terbesarnya?
1. Jumlahkan: $4x + 20 =$ [[180]].
2. Jadi $x =$ [[40]].
3. Ketiga sudutnya 40°, 60°, dan [[80]]°. Yang terakhir paling besar.
### Sudut luar
Sudut luar di titik B sebuah segitiga 118°. Sudut A besarnya 45°. Berapa sudut C?
jawab: 73
satuan: derajat
keliru: 62 | Itu sudut dalam di B. Yang ditanyakan sudut C.
keliru: 17 | Sudut luar sama dengan jumlah sudut A dan C, bukan 180 dikurangi keduanya.
bahas: Sudut luar di B sama dengan $\angle A + \angle C$. Jadi $\angle C = 118 - 45 = 73$ derajat.
:::

## Jebakan umum | Dua hal yang sering terlewat

:::jebakan
### Nilai x belum tentu jawabannya
salah: $x = 40$, jadi sudut terbesarnya 40°
benar: Masukkan $x$ ke setiap sudut dulu
Baca lagi pertanyaannya sebelum menulis jawaban.
### Sudut luar tidak menjumlah sudut di sebelahnya
salah: Sudut luar di B adalah jumlah sudut A dan B
benar: Sudut luar di B adalah jumlah sudut A dan C
Yang dijumlahkan adalah dua sudut yang **jauh** darinya.
:::

## Cek | Uji pemahamanmu

:::cek
Atap rumah berbentuk segitiga sama kaki. Sudut puncaknya 110°. Setiap sudut di kakinya adalah …

- [ ] 15°
- [ ] 20°
- [ ] 25°
- [x] 35°

Petunjuk: Kedua sudut kaki segitiga sama kaki sama besar.
Pembahasan: Sisa sudutnya $180 - 110 = 70$ derajat, dibagi dua menjadi 35°.
:::

:::cek
Mungkinkah sebuah segitiga punya dua sudut tumpul?

- [ ] Mungkin, kalau segitiganya besar
- [x] Tidak, karena jumlah dua sudut tumpul sudah lebih dari 180°
- [ ] Mungkin, kalau sudut ketiganya lancip
- [ ] Tidak, karena segitiga harus punya sudut siku-siku

Petunjuk: Jumlahkan dua sudut yang masing-masing lebih dari 90°.
Pembahasan: Dua sudut tumpul berjumlah lebih dari 180°, padahal ketiga sudutnya harus tepat 180°.
:::

:::cek
Pada segitiga PQR, sudut luar di R besarnya 124° dan sudut P sama dengan sudut Q. Besar sudut P adalah …

- [ ] 28°
- [ ] 56°
- [x] 62°
- [ ] 124°

Petunjuk: Sudut luar di R sama dengan jumlah sudut P dan Q.
Pembahasan: $\angle P + \angle Q = 124$ derajat dan keduanya sama besar, jadi $\angle P = 62$ derajat.
:::
