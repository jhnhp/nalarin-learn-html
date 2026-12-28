---
judul: Perkalian Titik dan Usaha
soal: 11, 12 | 11, 18 | 11, 12, 19
ringkas: Dua gerobak ditarik sama kuat sejauh 5 m, tetapi usahanya berbeda. Arah talinya ikut menentukan.
pola: sains
sampul: gambar/gerobak.webp
skrip: vektor
---

## Masalah | Dua tali, dua hasil

![Dua anak menarik gerobak berisi labu di jalan taman. Tali yang satu rebah, tali yang lain hampir tegak](gambar/gerobak.webp)

Kedua gerobak sama berat dan ditarik dengan gaya yang sama besar. Tali anak berbaju biru rebah, sedangkan tali anak berbaju jingga hampir tegak.

:::tanya
Setelah 5 meter, usaha siapa yang lebih besar?
:::

## Tebak dulu | Ditarik lurus ke atas

:::tebak tegak
Gerobak yang sedang meluncur mendatar ditarik 60 N lurus ke atas. Dalam 5 m, usaha gaya itu …
- 300 J, karena usaha adalah gaya kali jarak
- 150 J, karena arahnya kurang tepat
- * 0 J
terbukti: Gaya yang tegak lurus gerak tidak ikut memajukan gerobaknya.
meleset: Usahanya 0 J. Gaya yang tegak lurus gerak tidak ikut memajukan gerobaknya.
:::

## Simulasi | Putar arah gayanya

:::alat gerobak Gerobak yang selalu maju 5 m
Gerobak ini sudah meluncur. Ubah arah gayanya, lalu perhatikan bagian gaya yang searah gerak.
misi: nol | Dengan gaya 60 N, buat usahanya 0 J
misi: setengah | Dengan gaya 60 N, buat usahanya setengah dari yang terbesar
misi: minus | Buat usahanya tepat −100 J
:::

## Konsep dan contoh | Hanya yang searah yang dihitung

Usaha hanya memakai bagian gaya yang **searah perpindahan**. Cara mengalikan dua vektor seperti ini disebut **perkalian titik** (*dot product*). Hasilnya skalar, jadi tidak punya arah.

:::rumus Perkalian titik
$$\vec{A}\cdot\vec{B} = AB\cos\theta$$
$$W = \vec{F}\cdot\vec{s} = Fs\cos\theta$$
:::

:::tips Hasilnya bisa negatif
| Sudut apit | Hasil | Contoh |
|---|---|---|
| kurang dari 90° | positif | tali yang menarik gerobak |
| 90° | nol | tangan yang menahan tas saat berjalan mendatar |
| lebih dari 90° | negatif | gaya gesek dan rem |
:::

Bagaimana kalau sudutnya tidak diketahui? Pakai komponennya.

:::alat titik-petak Dua vektor di kertas berpetak
Ubah komponen B. Pita di garis A adalah bayangan B, yang disebut proyeksi.
misi: tegak | Buat hasilnya 0 tanpa membuat B nol
misi: lawan | Buat hasilnya −20
misi: kembar | Kalau B sama dengan A, hasilnya 20. Cari B lain yang hasilnya juga 20
:::

Kalikan komponen yang **sejenis**, lalu jumlahkan. Komponen x dan komponen y saling tegak lurus, jadi hasil kali titik keduanya nol.

:::rumus Lewat komponen
$$\vec{A}\cdot\vec{B} = A_xB_x + A_yB_y + A_zB_z$$
$$\cos\theta = \frac{\vec{A}\cdot\vec{B}}{AB}$$
:::

:::bertahap
### Usaha di ruang
Gaya $\vec{F} = 6\hat{i} - 2\hat{j} + 5\hat{k}$ N memindahkan benda dari titik (1, 4, 2) ke titik (5, 2, 3), dalam meter. Berapa usahanya?
1. Perpindahannya $\vec{s} = 4\hat{i} - 2\hat{j} + \hat{k}$ m.
2. $W = 6 \times 4 + (-2) \times (-2) + 5 \times 1$.
3. $W = 24 + 4 + 5 = 33$ J.
### Sudut di antara dua vektor
Tentukan sudut antara $\vec{A} = \hat{i} + \hat{j}$ dan $\vec{B} = \hat{j} + \hat{k}$.
1. Hanya komponen y yang sama-sama ada, jadi $\vec{A}\cdot\vec{B} =$ [[1]].
2. $A = B = \sqrt{2}$, jadi $AB =$ [[2]].
3. $\cos\theta = \frac{1}{2}$, jadi $\theta =$ [[60]] derajat.
### Coba sendiri
Vektor $5\hat{i} - 2\hat{j} + \hat{k}$ tegak lurus dengan $2\hat{i} + m\hat{j} + 4\hat{k}$. Berapa nilai $m$?
jawab: 7
keliru: 5 | Komponen z juga ikut dihitung.
keliru: -7 | Periksa tandanya: komponen y vektor pertama −2.
bahas: Tegak lurus berarti $10 - 2m + 4 = 0$, jadi $m = 7$.
:::

## Di dunia nyata | Mengukur seberapa searah

:::nyata
### Film yang disarankan
ikon: seni-teater
Isi film dan selera penonton bisa ditulis sebagai vektor. [Makin besar hasil kali titiknya](https://developers.google.com/machine-learning/recommendation/overview/candidate-generation), makin cocok filmnya.
### Rem sepeda
ikon: spidometer
Gaya gesek rem berlawanan arah dengan geraknya. Usahanya negatif, jadi sepedanya melambat.
:::

## Cek | Uji pemahamanmu

:::cek
Kereta luncur ditarik 30 N sejauh 10 m. Talinya membentuk sudut 37° dengan tanah ($\cos 37^\circ \approx 0,8$). Usaha gaya tariknya …

- [x] 240 J
- [ ] 180 J
- [ ] 300 J
- [ ] 375 J

Petunjuk: Hitung dulu bagian gaya yang searah tanah.
Pembahasan: $W = 30 \times 10 \times 0,8 = 240$ J.
:::

:::cek
Diketahui $\vec{A} = 2\hat{i} + 5\hat{j}$ dan $\vec{B} = -3\hat{i} + 2\hat{j}$. Nilai $\vec{A}\cdot\vec{B}$ …

- [ ] 16
- [ ] $-6\hat{i} + 10\hat{j}$
- [ ] −4
- [x] 4

Petunjuk: Kalikan komponen yang sejenis, lalu jumlahkan.
Pembahasan: $2 \times (-3) + 5 \times 2 = -6 + 10 = 4$. Hasilnya skalar, jadi tidak ada $\hat{i}$ dan $\hat{j}$ lagi.
:::

:::cek
Sebuah kotak bergeser 6 m di lantai. Gaya gesek 20 N menahannya. Usaha gaya gesek itu …

- [ ] 120 J
- [x] −120 J
- [ ] 0 J
- [ ] −26 J

Petunjuk: Berapa sudut antara gaya gesek dan arah geraknya?
Pembahasan: Sudutnya 180°, jadi $W = 20 \times 6 \times \cos 180^\circ = -120$ J.
:::
