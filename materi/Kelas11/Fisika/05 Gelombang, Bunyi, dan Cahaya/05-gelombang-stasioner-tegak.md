---
judul: Gelombang Stasioner
soal: | 3, 9 | 2, 8
ringkas: Dua gelombang bertemu, dan ada titik yang tidak pernah bergerak.
pola: sains
sampul: gambar/cokelat.webp
skrip: gelombang
---

## Masalah | Oven tanpa piring putar

![Sebatang cokelat di depan oven gelombang mikro. Hanya tiga tempat yang meleleh, dengan penggaris di bawahnya](gambar/cokelat.webp)

Piring putarnya dilepas, lalu sebatang cokelat dipanaskan sebentar. Hanya beberapa tempat yang meleleh, dan jaraknya selalu [sekitar 6,1 cm](https://uwaterloo.ca/centre-advanced-science-education/news/microwaving-chocolate-bar).

:::tanya
Kenapa cokelatnya tidak meleleh merata?
:::

## Tebak dulu | Puncak bertemu lembah

:::tebak temu
Di sebuah tali, puncak satu gelombang bertemu lembah gelombang lain yang sama tinggi. Pada saat itu, talinya …
- naik dua kali lebih tinggi
- * rata, seperti tidak ada gelombang
- bergetar tidak beraturan
terbukti: Simpangan keduanya dijumlahkan, dan hasilnya nol. Lihat garis ungu di alat berikut.
meleset: Talinya rata, karena simpangan ke atas dan ke bawah saling menghapus. Lihat garis ungu di alat berikut.
:::

## Simulasi | Cari titik yang diam

:::alat pantul Gelombang datang dan pantulannya
Gelombang biru datang dari kiri. Di ujung kanan, gelombang itu dipantulkan menjadi gelombang jingga.
misi: simpul | Geser garis hijau ke titik yang tidak pernah bergerak, selain ujung talinya
misi: perut | Geser garis hijau ke titik yang ayunannya paling lebar
misi: bebas | Ganti dengan ujung bebas, lalu cari lagi titik yang diam
:::

## Konsep dan contoh | Simpul dan perut

:::definisi Superposisi
Ketika dua gelombang bertemu, simpangannya **dijumlahkan**. Kalau hasilnya saling menguatkan, namanya **interferensi konstruktif**. Kalau saling menghapus, **interferensi destruktif**.
:::

Gelombang datang dan pantulannya membentuk **gelombang stasioner**. Titik yang selalu diam disebut **simpul** (S). Titik yang ayunannya paling lebar disebut **perut** (P).

:::svg gambar/simpul-perut.svg
Jaraknya diukur dari ujung pantul. Dua simpul berurutan berjarak $\tfrac{1}{2}\lambda$, simpul dan perut terdekat $\tfrac{1}{4}\lambda$.
:::

:::rumus Gelombang stasioner
Ujung terikat selalu menjadi simpul:
$$y = 2A\sin kx\cos\omega t$$
Ujung bebas selalu menjadi perut:
$$y = 2A\cos kx\sin\omega t$$
$x$ diukur dari ujung pantul.
:::

:::contoh Mengukur laju cahaya dengan cokelat
Dua tempat yang meleleh berjarak 6,1 cm. Frekuensi ovennya 2.450 MHz. Berapa laju gelombangnya?

1. Tempat yang meleleh adalah perut. Jarak dua perut $\dfrac{1}{2}\lambda$, jadi $\lambda = 2 \times 0,061 = 0,122$ m.
2. $f = 2.450$ MHz $= 2,45 \times 10^9$ Hz
3. $v = \lambda f$, yaitu $0,122 \times 2,45 \times 10^9 = 2,989 \times 10^8$ m/s

Jawaban: $2,989 \times 10^8$ m/s, hampir sama dengan laju cahaya
:::

:::bertahap
### Perut kedua
Gelombang 8 Hz merambat 3,2 m/s di tali yang ujungnya terikat. Berapa jarak perut ke-2 dari ujung itu?
1. $\lambda = \dfrac{3,2}{8} = 0,4$ m, atau 40 cm.
2. Urutan dari ujung: simpul, perut, simpul, perut. Perut ke-2 ada di $\dfrac{3}{4}\lambda$.
3. $\dfrac{3}{4} \times 40 = 30$ cm
### Ujungnya bebas
Panjang gelombangnya 28 cm, dan ujung talinya bebas bergerak.
1. Ujungnya perut. Simpul ke-1 di $\dfrac{1}{4}\lambda =$ [[7]] cm
2. Simpul ke-2 di $\dfrac{3}{4}\lambda =$ [[21]] cm
### Mengukur dari foto
Di foto sebuah tali, jarak simpul ke-1 sampai simpul ke-4 adalah 54 cm. Berapa panjang gelombangnya?
jawab: 36
satuan: cm
keliru: 27 | Dari simpul ke-1 sampai ke-4 ada 3 jarak, bukan 4.
keliru: 18 | Itu jarak dua simpul berurutan, baru setengah panjang gelombang.
bahas: Ada 3 jarak simpul, jadi $\dfrac{1}{2}\lambda = \dfrac{54}{3} = 18$ cm dan $\lambda = 36$ cm.
:::

:::info Catatan buku
Halaman 124 menyebut superposisi hanya terjadi pada gelombang yang koheren. Semua gelombang yang bertemu pasti dijumlahkan. Koheren, yaitu beda fasenya tetap, diperlukan supaya **pola hasilnya diam di tempat**.
:::

## Di dunia nyata | Memakai simpul dan perut

:::nyata
### Piring putar oven
ikon: putaran
Makanan diputar supaya bagian yang tadi di simpul ikut melewati perut. Panasnya jadi lebih merata.
### Peredam bising
ikon: seni-musik
Headphone peredam bising [membuat gelombang yang berlawanan fase](https://en.wikipedia.org/wiki/Active_noise_control) dengan bising dari luar. Keduanya saling menghapus di dekat telingamu.
:::

## Cek | Uji pemahamanmu

:::cek
Titik simpul pada gelombang stasioner selalu diam, karena di titik itu …

- [ ] gelombang datang tidak pernah sampai
- [ ] energinya sudah habis
- [ ] talinya paling berat
- [x] gelombang datang dan pantulannya selalu saling menghapus

Petunjuk: Ingat puncak yang bertemu lembah.
Pembahasan: Kedua gelombang melewati titik itu dengan simpangan yang selalu berlawanan. Jumlahnya nol setiap saat.
:::

:::cek
Jarak sebuah simpul ke perut terdekat 9 cm. Panjang gelombangnya …

- [ ] 9 cm
- [x] 36 cm
- [ ] 18 cm
- [ ] 27 cm

Petunjuk: Berapa bagian dari satu gelombang jarak simpul ke perut terdekat?
Pembahasan: Jaraknya $\dfrac{1}{4}\lambda$, jadi $\lambda = 4 \times 9 = 36$ cm.
:::

:::cek
Ujung tali diikat pada cincin licin yang bebas naik-turun di sebuah tiang. Pada gelombang stasionernya, ujung tali itu menjadi …

- [ ] simpul, karena talinya diikat
- [ ] simpul, karena tiangnya diam
- [x] perut, karena ujungnya bebas bergerak
- [ ] titik di antara simpul dan perut

Petunjuk: Yang menentukan bukan ikatannya, tetapi boleh tidaknya ujung itu bergerak.
Pembahasan: Cincinnya bebas naik-turun, jadi ujung talinya bebas. Di sana ayunannya paling lebar.
:::
