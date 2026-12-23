---
judul: Segitiga Sebangun
soal: 9, 11
ringkas: Untuk segitiga, cukup dua sudut yang sama. Sisanya mengikuti.
pola: matematika
sampul: gambar/dua-penggaris-segitiga.webp
lama: syarat-kesebangunan-segitiga-sss-sas
---

## Teka-teki | Besar dan kecil, sudutnya?

![Penggaris segitiga besar berwarna biru dan penggaris segitiga kecil berwarna jingga di atas meja](gambar/dua-penggaris-segitiga.webp)

Kedua penggaris ini punya sudut 90° dan 60°.

:::tebak dua-penggaris
Apakah keduanya pasti sebangun?
- belum tentu, sisinya harus diukur dulu
- * pasti, karena sudut ketiganya juga sama
- tidak, karena ukurannya berbeda
terbukti: Sudut ketiganya sama-sama 30°, dan segitiga dengan sudut yang sama pasti sebangun.
meleset: Sudut ketiganya pasti 30° di kedua penggaris. Segitiga dengan sudut yang sama selalu sebangun.
:::

## Cari polanya | Ubah satu, bandingkan keduanya

:::sim sim/segitiga-sebangun.html 740 Dua segitiga
Ubah faktor skalanya dan lihat kolom terakhir. Lalu regangkan segitiga PQR ke samping. Apa yang berubah lebih dulu, sisinya atau sudutnya?
:::

## Kenapa begitu | Tiga sudut mengunci bentuknya

Jumlah sudut segitiga selalu 180°. Kalau dua pasang sudut sudah sama, pasangan ketiganya pasti sama. Segitiga dengan tiga sudut tertentu hanya punya satu bentuk, jadi yang bisa berbeda hanya ukurannya.

Ini **hanya berlaku untuk segitiga**. Persegi panjang bisa sama semua sudutnya, tetapi berbeda bentuk.

## Rumus dan syaratnya | Cukup salah satu

:::svg gambar/tiga-syarat.svg
Kalau salah satu syarat terpenuhi, kedua segitiga pasti sebangun.
:::

### Garis yang sejajar dengan salah satu sisi

:::svg gambar/garis-sejajar-sisi.svg
DE sejajar BC, jadi sudut hijaunya sehadap dan sama besar. Sudut A dipakai bersama.
:::

Jadi $\triangle ADE \sim \triangle ABC$, dan $\dfrac{AD}{AB} = \dfrac{AE}{AC} = \dfrac{DE}{BC}$.

## Contoh bertahap | Mencari sisi yang belum diketahui

:::bertahap
### Garis sejajar di dalam segitiga
Pada gambar di atas, $AD = 6$ cm, $DB = 3$ cm, dan $DE = 8$ cm. Berapa BC?
1. Sisi segitiga besarnya $AB = 6 + 3 = 9$ cm.
2. Faktor skalanya $9 : 6 = 1{,}5$.
3. $BC = 8 \times 1{,}5 = 12$ cm.
### Tiga sisi diketahui
Apakah segitiga bersisi 10, 14, 20 cm sebangun dengan segitiga bersisi 30, 15, 21 cm?
1. Urutkan dulu dari yang terpendek: 15, 21, [[30]].
2. Bandingkan: $15 : 10 = 1{,}5$ dan $21 : 14 =$ [[1,5]].
3. $30 : 20 =$ [[1,5]]. Semuanya sama, jadi kedua segitiga sebangun.
### Sisi yang bersesuaian
$\triangle ABC \sim \triangle KLM$, dengan $AB = 9$ cm, $BC = 15$ cm, dan $KL = 12$ cm. Berapa LM?
jawab: 20
satuan: cm
keliru: 18 | Kamu menambah 3 cm. Sisi yang bersesuaian dikali, bukan ditambah.
keliru: 11,25 | Faktor skalanya terbalik. Segitiga KLM lebih besar.
bahas: AB berpasangan dengan KL, jadi faktor skalanya $\dfrac{12}{9} = \dfrac43$. Maka $LM = 15 \times \dfrac43 = 20$ cm.
:::

## Jebakan umum | Pasangannya harus tepat

:::jebakan
### Memakai DB sebagai sisi segitiga
salah: $\dfrac{AD}{DB} = \dfrac{DE}{BC}$
benar: $\dfrac{AD}{AB} = \dfrac{DE}{BC}$
DB bukan sisi segitiga mana pun. Sisi segitiga besar adalah AB, yaitu AD ditambah DB.
### Sudutnya harus diapit
salah: Dua sisi sebanding dan satu sudut mana pun sama, pasti sebangun
benar: Sudutnya harus berada di antara kedua sisi itu
Sudut di tempat lain masih bisa menghasilkan dua segitiga yang berbeda bentuk.
:::

## Cek | Uji pemahamanmu

:::cek
Segitiga pertama bersudut 35° dan 85°. Segitiga kedua bersudut 60° dan 35°. Kedua segitiga itu …

- [ ] tidak sebangun, karena 85° tidak sama dengan 60°
- [x] sebangun, karena ketiga pasang sudutnya sama
- [ ] kongruen, karena sudutnya sama
- [ ] sebangun hanya kalau sisinya sama panjang

Petunjuk: Hitung sudut ketiga masing-masing segitiga.
Pembahasan: Sudut ketiga segitiga pertama 60°, dan segitiga kedua 85°. Jadi keduanya bersudut 35°, 60°, dan 85°.
:::

:::cek
Segitiga manakah yang sebangun dengan segitiga bersisi 5 cm, 12 cm, dan 13 cm?

- [ ] 8 cm, 15 cm, 16 cm
- [ ] 10 cm, 17 cm, 18 cm
- [x] 12,5 cm, 30 cm, 32,5 cm
- [ ] 15 cm, 36 cm, 40 cm

Petunjuk: Bagi setiap sisi dengan pasangannya, mulai dari yang terpendek.
Pembahasan: $12{,}5 : 5 = 2{,}5$, $30 : 12 = 2{,}5$, dan $32{,}5 : 13 = 2{,}5$. Pada pilihan terakhir, $40 : 13$ bukan 3.
:::

:::cek
Pada segitiga PQR, titik S di PQ dan T di PR, dengan ST sejajar QR. Diketahui $PS = 4$ cm, $PQ = 10$ cm, dan $QR = 15$ cm. Panjang ST adalah …

- [x] 6 cm
- [ ] 9 cm
- [ ] 10 cm
- [ ] 37,5 cm

Petunjuk: Segitiga kecilnya PST dan segitiga besarnya PQR.
Pembahasan: $\dfrac{ST}{QR} = \dfrac{PS}{PQ} = \dfrac{4}{10}$, jadi $ST = 15 \times 0{,}4 = 6$ cm.
:::
