---
judul: Tabel Dua Arah
ringkas: Pertanyaannya hampir sama, tetapi jawabannya jauh berbeda. Kuncinya ada di pembaginya.
pola: matematika
sampul: gambar/sarapan.webp
skrip: peluang
---

## Teka-teki | Yang tidak sarapan lebih mengantuk?

![Sepiring roti, telur, dan tomat, dengan segelas susu dan jam weker](gambar/sarapan.webp)

Dua ratus siswa ditanya dua hal: tadi pagi sarapan atau tidak, dan di jam pertama mengantuk atau tidak. Datanya contoh.

:::tanya
Bagaimana cara membandingkan kedua kelompok, padahal jumlah siswanya tidak sama?
:::

## Cari polanya | Ganti pembaginya

:::alat dua-arah Sarapan dan mengantuk
Kotak berwarna menunjukkan siapa yang dihitung. Kotak hijau menunjukkan yang dicari.
misi: sarapan | Cari peluang mengantuk di antara yang sarapan
misi: tanpa | Cari peluang mengantuk di antara yang tidak sarapan
misi: balik | Cari peluang tidak sarapan di antara yang mengantuk
:::

## Kenapa begitu | Kelompoknya mengecil

Kata "di antara yang …" membatasi siapa yang dihitung. Hanya baris atau kolom itu yang dipakai, jadi pembaginya bukan lagi 200.

Peluang mengantuk 0,15 di antara yang sarapan dan 0,45 di antara yang tidak. Karena berbeda, sarapan dan mengantuk **tidak saling bebas** di data ini.

## Rumus dan syaratnya | Peluang bersyarat dari tabel

:::rumus Peluang B di antara A
$$P(B \mid A) = \frac{n(A \cap B)}{n(A)}$$
:::

:::awas Urutannya penting
"Mengantuk di antara yang tidak sarapan" adalah $\frac{36}{80}$. "Tidak sarapan di antara yang mengantuk" adalah $\frac{36}{54}$. Pembilangnya sama, pembaginya berbeda.
:::

## Contoh bertahap | Tentukan pembaginya dulu

| | Pakai helm | Tidak | Jumlah |
|---|:--:|:--:|:--:|
| Jarak dekat | 24 | 36 | 60 |
| Jarak jauh | 81 | 9 | 90 |
| Jumlah | 105 | 45 | 150 |

:::bertahap
### Dari semua pengendara
Berapa peluang seorang pengendara memakai helm?
1. Pembaginya semua pengendara, 150.
2. Yang memakai helm 105.
3. Peluangnya $\frac{105}{150} = 0,7$.
### Di antara yang jaraknya dekat
Berapa peluang memakai helm di antara yang jaraknya dekat?
1. Pembaginya hanya yang dekat, yaitu [[60]].
2. Di antaranya yang memakai helm [[24]].
3. Peluangnya [[0,4]].
### Di antara yang tidak memakai helm
Berapa peluang jaraknya dekat di antara yang tidak memakai helm?
jawab: 0,8|36/45|4/5
keliru: 0,6 | $\frac{36}{60}$ memakai pembagi yang salah. Lihat kolom "tidak".
keliru: 0,24 | $\frac{36}{150}$ menghitung dari semua pengendara.
bahas: Yang tidak memakai helm 45 orang, dan 36 di antaranya berjarak dekat. Peluangnya $\frac{36}{45} = 0,8$.
:::

## Jebakan umum | Pembagi yang tertukar

:::jebakan
### Selalu membagi dengan jumlah semua
salah: Di antara yang sarapan, peluang mengantuk $\frac{18}{200}$
benar: Peluangnya $\frac{18}{120} = 0,15$
### Membandingkan banyak orang, bukan peluang
salah: Yang sarapan dan segar 102, yang tidak sarapan dan segar 44, jadi sarapan pasti membuat segar
benar: Bandingkan peluangnya, dan ingat bahwa berhubungan belum tentu menyebabkan
:::

## Cek | Uji pemahamanmu

:::cek
Di sebuah kelas, 12 dari 18 siswi dan 8 dari 14 siswa suka membaca. Peluang suka membaca di antara siswi adalah …

- [x] $\frac23$
- [ ] $\frac{12}{32}$
- [ ] $\frac{18}{32}$
- [ ] $\frac47$

Petunjuk: Pembaginya hanya siswi.
Pembahasan: $\frac{12}{18} = \frac23$. Jawaban $\frac{12}{32}$ membagi dengan seluruh kelas.
:::

:::cek
Dari data kelas yang sama, peluang seorang yang suka membaca adalah siswi …

- [ ] $\frac{12}{32}$
- [ ] $\frac{18}{32}$
- [x] $\frac{12}{20}$
- [ ] $\frac{12}{18}$

Petunjuk: Berapa orang yang suka membaca seluruhnya?
Pembahasan: Yang suka membaca $12 + 8 = 20$ orang, dan 12 di antaranya siswi. Pecahan $\frac{12}{18}$ menjawab pertanyaan sebelumnya.
:::

:::cek
Dua kejadian saling bebas kalau …

- [ ] keduanya tidak pernah terjadi bersama
- [ ] jumlah peluangnya 1
- [ ] peluang keduanya sama besar
- [x] peluang yang satu tetap sama, baik yang lain terjadi maupun tidak

Petunjuk: Ingat lampu lalu lintas yang bekerja sendiri-sendiri.
Pembahasan: Saling bebas berarti $P(B \mid A) = P(B)$. Pilihan pertama adalah arti saling lepas.
:::
