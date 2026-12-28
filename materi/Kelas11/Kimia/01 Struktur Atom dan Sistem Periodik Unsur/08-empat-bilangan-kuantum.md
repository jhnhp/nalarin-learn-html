---
judul: Empat Bilangan Kuantum
soal: 5, 13
ringkas: Setiap elektron di alam semesta punya alamat lengkap. Cukup empat angka.
pola: sains
sampul: gambar/asrama.webp
skrip: atom
---
## Masalah | Mencari satu penghuni

![Asrama empat lantai pada senja hari, beberapa jendelanya menyala](gambar/asrama.webp)

Untuk menemukan seorang penghuni asrama, kamu perlu empat keterangan: **lantai**, **lorong**, **kamar**, dan **ranjang** atas atau bawah.

:::tanya
Bisakah elektron di dalam atom diberi alamat seperti itu?
:::

## Tebak dulu | Lantai yang lebih tinggi

:::tebak kamar-lantai
Di asrama atom, lantai 1 hanya punya satu kamar. Berapa kamar di lantai 2?
- dua
- tiga
- * empat
terbukti: Empat: satu kamar s dan tiga kamar p. Makin jauh dari inti, makin banyak tempatnya.
meleset: Empat: satu kamar s dan tiga kamar p. Makin jauh dari inti, makin banyak tempatnya.
:::

## Simulasi | Cari alamatnya

:::alat alamat Asrama elektron
Bola biru adalah elektronnya. Tidak semua alamat ada, jadi coba juga yang aneh.
misi: tengah | Taruh elektron di kamar tengah lorong 2p
misi: lorong | Cari lorong yang baru ada di lantai 4
misi: mustahil | Temukan alamat yang tidak ada
:::

## Konsep dan contoh | Arti keempat angkanya

| Bilangan kuantum | Nilainya | Menunjukkan |
|---|---|---|
| Utama, $n$ | $1, 2, 3, \dots$ | kulit dan ukuran |
| Azimut, $l$ | $0$ sampai $n - 1$ | bentuk orbital |
| Magnetik, $m$ | $-l$ sampai $+l$ | arah orbital |
| Spin, $s$ | $+\frac{1}{2}$ atau $-\frac{1}{2}$ | arah spin |

Nilai $l$ punya nama huruf, dan kulitnya juga.

:::svg gambar/huruf-kuantum.svg
Banyak orbital di setiap subkulit selalu ganjil: 1, 3, 5, 7.
:::

:::rumus Daya tampung kulit ke-$n$
$$\text{banyak orbital} = n^2$$
$$\text{banyak elektron} = 2n^2$$
:::

:::contoh Menghitung kamar di kulit N
Kulit N adalah kulit keempat, $n = 4$. Berapa orbital dan berapa elektron yang muat?

1. Subkulitnya 4s, 4p, 4d, dan 4f, dengan $1 + 3 + 5 + 7 = 16$ orbital.
2. Setiap orbital memuat dua elektron, jadi $2 \times 16 = 32$ elektron.

Jawaban: 16 orbital dan 32 elektron. Hasilnya sama dengan $4^2$ dan $2 \times 4^2$.
:::

:::info Spin bukan putaran gasing
Buku menggambarkan spin sebagai arah putar elektron. Itu hanya kiasan. Elektron tidak benar-benar berputar, tetapi bersikap seperti magnet kecil yang hanya punya **dua** arah.
:::

## Di dunia nyata | Dua arah, tidak lebih

:::nyata
### Berkas yang terbelah dua
ikon: magnet
Pada 1922, Otto Stern dan Walther Gerlach melewatkan atom perak di dekat magnet. Berkasnya terbelah menjadi tepat dua, tanda adanya spin. ([Physics Today](https://physicstoday.aip.org/features/stern-and-gerlach-how-a-bad-cigar-helped-reorient-atomic-physics))
### Jam yang menentukan satu detik
ikon: jam
Satu detik dihitung dari 9.192.631.770 getaran cahaya yang muncul ketika spin elektron terluar sesium berbalik arah. ([BIPM](https://www.bipm.org/en/si-base-units/second))
:::

## Cek | Uji pemahamanmu

:::cek
Alamat elektron manakah yang **mungkin**?

- [x] $n = 3,\ l = 1,\ m = 0,\ s = -\frac{1}{2}$
- [ ] $n = 2,\ l = 2,\ m = 0,\ s = +\frac{1}{2}$
- [ ] $n = 1,\ l = 0,\ m = 1,\ s = +\frac{1}{2}$
- [ ] $n = 4,\ l = 1,\ m = -2,\ s = -\frac{1}{2}$

Petunjuk: Nilai $l$ paling besar $n - 1$, dan $m$ paling besar $l$.
Pembahasan: Di pilihan kedua $l$ tidak boleh sama dengan $n$. Di pilihan ketiga dan keempat, $m$ melebihi $l$.
:::

:::cek
Berapa banyak nilai $m$ yang mungkin untuk $l = 3$?

- [ ] 3
- [ ] 5
- [ ] 6
- [x] 7

Petunjuk: Hitung dari $-3$ sampai $+3$, termasuk nol.
Pembahasan: Nilainya $-3, -2, -1, 0, +1, +2, +3$. Jadi subkulit f punya 7 orbital.
:::

:::cek
Dua elektron punya $n$, $l$, dan $m$ yang sama. Artinya keduanya …

- [ ] berada di atom yang berbeda
- [x] berada di orbital yang sama
- [ ] punya spin yang sama
- [ ] tidak mungkin ada

Petunjuk: Lantai, lorong, dan kamarnya sama.
Pembahasan: Ketiga angka itu menunjuk satu kamar, yaitu satu orbital. Yang membedakan keduanya hanya spinnya.
:::
