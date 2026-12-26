---
judul: Gaya Gesek
soal: 10, 15 | 8 | 2
ringkas: Lemari paling sulit digeser tepat sebelum ia bergerak.
pola: sains
sampul: gambar/lemari.webp
skrip: newton
---

## Masalah | Lemari yang menolak digeser

![Seorang anak mendorong lemari besar, anak lain bersiap menarik karpet di bawahnya](gambar/lemari.webp)

Kamu mendorong lemari, dan ia diam. Dorong lebih kuat, masih diam. Sedikit lagi, tiba-tiba ia meluncur dan terasa lebih ringan.

:::tanya
Kenapa memulai lebih sulit daripada meneruskan?
:::

## Tebak dulu | Lemari yang masih diam

:::tebak diam
Lemari 40 kg didorong 100 N dan tetap diam. Besar gaya geseknya …
- nol, karena tidak ada yang bergerak
- * tepat 100 N
- lebih dari 100 N, karena lemarinya menang
terbukti: Lemari diam, jadi resultannya nol. Gaya gesek menyesuaikan diri dengan doronganmu.
meleset: Tepat 100 N. Lemari diam, jadi resultannya nol. Gaya gesek menyesuaikan diri dengan doronganmu.
:::

## Simulasi | Geser lemarinya

:::alat lemari Dorong pelan-pelan
Lemari 40 kg, dan ubinnya kering. Tambah dorongannya sedikit demi sedikit dan perhatikan grafiknya.
misi: puncak | Di ubin, cari gaya gesek terbesar sebelum lemari bergeser
misi: tetap | Setelah lemari bergeser, jaga supaya kecepatannya tetap
misi: karpet | Geser lemari yang berdiri di atas karpet
:::

## Konsep dan contoh | Statis dan kinetis

:::rumus Gaya gesek
$$f_s \le \mu_s N$$

$$f_k = \mu_k N$$

$f_s$ gesek statis saat benda diam (N), $f_k$ gesek kinetis saat benda bergeser (N), $\mu$ koefisien gesek, dan $N$ gaya normal (N). Gesek statis **maksimum** besarnya $\mu_s N$. Pada lantai datar yang didorong mendatar, $N = mg$.
:::

:::svg gambar/gerigi.svg
Gambaran sederhananya: saat diam, permukaannya sempat saling menancap. Saat bergeser, puncaknya hanya bersentuhan sebentar.
:::

| Permukaan | $\mu_s$ | $\mu_k$ |
|---|---|---|
| Karet di beton kering | 1,0 | 0,7 |
| Kayu di kayu | 0,5 | 0,3 |
| Baja di es | 0,04 | 0,02 |

Angkanya dari [OpenStax](https://openstax.org/books/university-physics-volume-1/pages/6-2-friction).

:::bertahap
### Peti di gudang
Peti 20 kg didorong mendatar 100 N. $\mu_s = 0{,}4$ dan $\mu_k = 0{,}3$. Berapa percepatannya?
1. Gaya normalnya $N = 20 \times 10 = 200$ N.
2. Batas gesek statisnya $0{,}4 \times 200 = 80$ N. Dorongannya lebih besar, jadi peti bergeser.
3. Gesek kinetisnya $0{,}3 \times 200 = 60$ N.
4. $a = (100 - 60) \div 20 = 2$ m/s².
### Kardus yang meluncur
Kardus 5 kg dilepas di lantai dengan kecepatan 4 m/s. $\mu_k = 0{,}2$. Berapa jauh ia meluncur?
1. Gaya geseknya $0{,}2 \times 50 =$ [[10]] N.
2. Perlambatannya $10 \div 5 =$ [[2]] m/s².
3. Jaraknya $\dfrac{v^2}{2a} = \dfrac{4^2}{2 \times 2} =$ [[4]] m.
### Peti yang ditarik miring
Peti 20 kg sedang bergeser dan ditarik 100 N dengan tali yang miring $37^\circ$ ke atas. $\mu_k = 0{,}25$. Berapa percepatannya? Pakai $\sin 37^\circ \approx 0{,}6$ dan $\cos 37^\circ \approx 0{,}8$.
jawab: 2,25
satuan: m/s²
keliru: 1,5 | Itu memakai $N = 200$ N. Tali ikut mengangkat peti, jadi gaya normalnya lebih kecil.
keliru: 4 | Gaya geseknya belum dikurangkan.
bahas: $N = 200 - 60 = 140$ N, jadi $f_k = 0{,}25 \times 140 = 35$ N. Bagian mendatarnya 80 N, dan $a = (80 - 35) \div 20 = 2{,}25$ m/s².
:::

:::info Catatan buku
Buku halaman 74 menulis $f_s = \mu_s N$. Itu nilai **terbesarnya**, tepat saat benda hampir bergeser. Sebelum itu, gesek statis hanya sebesar dorongannya.
:::

## Di dunia nyata | Dicari dan dihindari

:::nyata
### Rem ABS
ikon: spidometer
Roda yang terkunci meluncur di jalan, dan gesekannya turun menjadi kinetis. ABS mencegah roda terkunci. Dalam [pengujian](https://www.nhtsa.gov/document/nhtsa-light-vehicle-antilock-brake-system-research-program-task-5253-test-track-examination), mobil hampir selalu lebih stabil dan biasanya berhenti lebih cepat.
### Lututmu
ikon: tulang
Cairan sendi membuat koefisien geseknya hanya [0,016](https://openstax.org/books/university-physics-volume-1/pages/6-2-friction), lebih licin daripada baja di es.
### Lantai basah
ikon: tetes
Air mengurangi gesekan sepatu. Karena itu langkah pendek lebih aman di lantai basah.
:::

## Cek | Uji pemahamanmu

:::cek
Kardus 4 kg berada di lantai dengan $\mu_s = 0{,}5$ dan $\mu_k = 0{,}3$. Gaya mendatar yang membuatnya **mulai** bergeser harus lebih dari …

- [ ] 2 N
- [ ] 12 N
- [ ] 40 N
- [x] 20 N

Petunjuk: Yang harus dilampaui adalah batas gesek statisnya.
Pembahasan: $N = 40$ N, jadi batasnya $0{,}5 \times 40 = 20$ N.
:::

:::cek
Sebuah balok bisa diletakkan rebah atau tegak di lantai yang sama. Gesek kinetisnya saat ditarik …

- [ ] lebih besar saat rebah, karena alasnya lebih luas
- [x] sama saja
- [ ] lebih besar saat tegak, karena lebih tinggi
- [ ] nol saat tegak

Petunjuk: Lihat rumusnya. Adakah luas permukaan di sana?
Pembahasan: $f_k = \mu_k N$. Berat dan bahannya tidak berubah, jadi gesekannya juga tidak.
:::

:::cek
Batu es meluncur di lantai es dengan $\mu_k = 0{,}03$. Perlambatannya …

- [ ] bergantung pada massa batu es
- [ ] 0,03 m/s²
- [x] 0,3 m/s²
- [ ] 3 m/s²

Petunjuk: Tulis $f_k = \mu_k mg$, lalu bagi dengan $m$.
Pembahasan: Massanya tercoret: $a = \mu_k g = 0{,}03 \times 10 = 0{,}3$ m/s².
:::
