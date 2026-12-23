---
judul: Membaca Diagram Pencar
soal: 4 | 2, 4 | 4
ringkas: Enam lilin yang sama dipadamkan pada waktu yang berbeda. Sisa panjangnya bercerita tentang lama menyalanya.
pola: matematika
sampul: gambar/lilin-sisa.webp
skrip: bivariat
---

## Teka-teki | Lilin mana yang paling lama menyala?

![Enam lilin berjajar, makin ke kanan makin pendek](gambar/lilin-sisa.webp)

Semula keenam lilin ini sama panjang. Datanya contoh.

| Lama menyala (menit) | 10 | 20 | 30 | 40 | 60 | 80 |
|:--|:--:|:--:|:--:|:--:|:--:|:--:|
| Sisa panjang (cm) | 18 | 17 | 16 | 14 | 11 | 8 |

:::tanya
Kalau setiap lilin menjadi satu titik, ke mana arah titik-titiknya?
:::

## Cari polanya | Susun sendiri titiknya

:::alat titik Tujuh titik yang bisa digeser
Geser setiap titik naik atau turun.
misi: naik | Buat arahnya positif dan kuat
misi: turun | Buat arahnya negatif dan kuat
misi: lengkung | Buat polanya melengkung
:::

## Kenapa begitu | Satu titik memuat dua data

Titik setiap lilin diletakkan menurut lama menyala (ke kanan) dan sisa panjangnya (ke atas). Makin lama menyala, makin pendek sisanya, jadi titik-titiknya turun ke kanan.

- Sumbu $x$: yang dipakai untuk memperkirakan, disebut **variabel independen** (variabel bebas).
- Sumbu $y$: yang diperkirakan, disebut **variabel dependen** (variabel terikat).

## Rumus dan syaratnya | Arah, bentuk, lalu kekuatan

:::svg gambar/arah-bentuk-kekuatan.svg
Bacalah dengan urutan yang sama: arah, bentuk, kekuatan.
:::

| Yang dibaca | Pilihannya |
|---|---|
| Arah | **Positif**: $y$ naik saat $x$ naik. **Negatif**: $y$ turun. Atau tidak ada arah |
| Bentuk | **Linear** (mengikuti garis lurus) atau **nonlinear** (melengkung) |
| Kekuatan | **Kuat** kalau titiknya rapat ke satu garis, **lemah** kalau menyebar |

Asosiasi antara dua variabel numerikal disebut **korelasi**.

## Contoh bertahap | Sebutkan ketiganya

:::bertahap
### Enam lilin
Bagaimana hubungan lama menyala dan sisa panjang lilin?
1. Arahnya negatif: sisa panjangnya turun dari 18 sampai 8 cm.
2. Bentuknya linear: setiap 20 menit, panjangnya berkurang hampir tetap, sekitar 3 cm.
3. Titiknya rapat ke satu garis, jadi korelasinya **negatif kuat**.
### Mengecat pagar
Pagar yang sama dicat oleh 1, 2, 3, 4, atau 6 orang. Lamanya 12, 6, 4, 3, dan 2 jam.
1. Makin banyak orang, makin sebentar, jadi arahnya [[negatif]].
2. Dari 1 ke 2 orang, lamanya berkurang [[6]] jam. Dari 3 ke 4 orang, hanya berkurang [[1]] jam.
3. Turunnya tidak tetap, jadi bentuknya [[nonlinear|melengkung|tidak linear|kurva|lengkung]].
### Satu yang tidak ikut pola
Keras suara diukur di baris kursi 1 sampai 6 sebuah aula: 92, 88, 85, 64, 79, dan 76 desibel. Di baris ke berapa pengukurannya perlu diperiksa lagi?
jawab: 4
keliru: 6 | 76 desibel masih sesuai polanya: makin ke belakang, makin pelan.
keliru: 1 | Baris 1 paling dekat dengan panggung, jadi wajar paling keras.
bahas: Suaranya turun sedikit demi sedikit, sekitar 3 desibel setiap baris. Di baris 4 nilainya tiba-tiba 64, lalu naik lagi ke 79.
:::

## Jebakan umum | Terburu-buru membaca

:::jebakan
### Turun dikira lemah
salah: Titiknya turun ke kanan, jadi korelasinya lemah
benar: Turun berarti negatif. Kuat atau lemah dilihat dari rapatnya
### Melengkung dikira tidak berhubungan
salah: Titiknya tidak lurus, jadi tidak ada hubungan
benar: Hubungannya ada, tetapi nonlinear
### Sumbunya tertukar
salah: Sisa panjang di sumbu $x$, karena dicatat belakangan
benar: Lama menyala di sumbu $x$, karena dipakai untuk memperkirakan sisa panjang
:::

## Cek | Uji pemahamanmu

:::cek
Titik-titik di sebuah diagram pencar naik ke kanan, tetapi tersebar jauh dari garisnya. Korelasinya …

- [ ] negatif lemah
- [x] positif lemah
- [ ] positif kuat
- [ ] tidak linear

Petunjuk: Baca arahnya dulu, baru rapatnya.
Pembahasan: Naik ke kanan berarti positif. Titiknya tersebar jauh dari garisnya, jadi lemah.
:::

:::cek
Seorang pelari ingin memperkirakan denyut jantungnya dari kecepatan larinya. Di sumbu $x$ sebaiknya ditaruh …

- [ ] denyut jantung, karena lebih penting
- [ ] denyut jantung, karena angkanya lebih besar
- [ ] salah satu saja, hasilnya sama
- [x] kecepatan lari, karena dipakai untuk memperkirakan

Petunjuk: Mana yang diketahui lebih dulu?
Pembahasan: Kecepatan lari adalah variabel independen, jadi di sumbu $x$. Denyut jantung diperkirakan darinya, jadi di sumbu $y$.
:::

:::cek
Tanaman yang disiram 1, 2, 3, 4, dan 5 gelas air setiap minggu tingginya 6, 14, 19, 13, dan 5 cm. Hubungannya …

- [ ] positif kuat, karena tingginya sampai 19 cm
- [ ] tidak ada, karena tingginya naik lalu turun
- [x] nonlinear, karena naik lalu turun
- [ ] negatif kuat, karena berakhir di 5 cm

Petunjuk: Bayangkan bentuk kelima titiknya.
Pembahasan: Titiknya naik sampai 3 gelas, lalu turun. Polanya jelas, tetapi melengkung.
:::
