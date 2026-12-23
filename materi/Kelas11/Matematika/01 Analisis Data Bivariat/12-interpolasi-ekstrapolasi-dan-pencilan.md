---
judul: Interpolasi dan Ekstrapolasi
soal: 5, 19, 20 | 19, 20 | 6, 20
ringkas: Garis yang sangat cocok untuk anak berumur 6 sampai 12 tahun meramalkan tinggi 320 cm saat ia berumur 40.
pola: matematika
sampul: gambar/ukur-tinggi.webp
skrip: bivariat
---

## Teka-teki | Setinggi apa saat berumur 40?

![Papan pengukur tinggi badan bergambar jerapah di dinding, dengan bangku kecil dan sepasang sepatu anak](gambar/ukur-tinggi.webp)

Tinggi seorang anak dicatat setiap ulang tahun (contoh). Garis best-fit-nya $\hat{y} = 80 + 6x$, dengan $r \approx 0,998$.

| Umur (tahun) | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|:--|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| Tinggi (cm) | 117 | 121 | 128 | 134 | 139 | 147 | 152 |

:::tebak umur-empat-puluh
Menurut garis itu, berapa tingginya saat berumur 40 tahun?
- 152 cm
- 175 cm
- * 320 cm
terbukti: $80 + 6 \times 40 = 320$ cm, lebih tinggi daripada ring basket.
meleset: $80 + 6 \times 40 = 320$ cm. Garisnya tidak tahu bahwa manusia berhenti tumbuh.
:::

## Cari polanya | Geser umurnya

:::alat jangkauan Sejauh apa garisnya bisa dipercaya?
misi: dalam | Ramalkan tingginya saat berumur 8,5 tahun
misi: rekor | Temukan umur saat ramalannya baru melewati manusia tertinggi yang pernah tercatat
:::

## Kenapa begitu | Garisnya hanya tahu datanya

Garis itu dibuat dari umur 6 sampai 12 tahun. Di sela-sela data, polanya sudah terlihat. Di luarnya, kita hanya **menganggap** polanya berlanjut, padahal setelah remaja orang berhenti bertambah tinggi.

Manusia tertinggi yang pernah tercatat [272 cm](https://www.guinnessworldrecords.com/world-records/tallest-man-ever).

## Rumus dan syaratnya | Lihat jangkauan datanya dulu

| | Interpolasi | Ekstrapolasi |
|---|---|---|
| Letak $x$ | Di dalam jangkauan data | Di luar jangkauan data |
| Contohnya | Umur 8,5 tahun | Umur 40 tahun |
| Kepercayaan | Cukup bisa dipercaya | Makin jauh, makin tidak pasti |

Cara menghitungnya sama: masukkan $x$ ke persamaan garis. Yang berbeda adalah seberapa jauh hasilnya boleh dipercaya.

:::awas r yang besar tidak menjamin
$r \approx 0,998$ hanya berarti titik-titik yang **ada** rapat ke garis. Ia tidak berkata apa-apa tentang umur 40 tahun.
:::

## Contoh bertahap | Hitung, lalu periksa jangkauannya

:::bertahap
### Kain setelah 2,5 jam
Berat kain dicatat pada jam ke-0 sampai ke-4. Garis best-fit-nya $\hat{y} = 8,6 - 1,3x$. Perkirakan beratnya setelah 2,5 jam.
1. $\hat{y} = 8,6 - 1,3 \times 2,5 = 5,35$ ons.
2. 2,5 berada di antara 0 dan 4, jadi ini **interpolasi**.
3. Hasilnya masuk akal: di antara berat pada jam ke-2 dan jam ke-3.
### Kain setelah 7 jam
Pakai garis yang sama untuk 7 jam.
1. $\hat{y} = 8,6 - 1,3 \times 7 =$ [[-0,5]] ons.
2. 7 berada di luar jangkauan 0 sampai 4, jadi ini [[ekstrapolasi]].
3. Berat tidak mungkin negatif. Kain yang sudah kering beratnya tidak berkurang lagi.
### Lilin yang menyala
Garis $\hat{y} = 20 - 0,15x$ dibuat dari lilin yang menyala 10 sampai 80 menit, dengan $\hat{y}$ sisa panjangnya (cm). Perkirakan sisa panjangnya setelah 50 menit.
jawab: 12,5
satuan: cm
keliru: 27,5 | Lilinnya memendek, jadi dikurangi.
keliru: 7,5 | 7,5 cm adalah bagian yang sudah terbakar.
bahas: $\hat{y} = 20 - 0,15 \times 50 = 12,5$ cm. 50 menit di dalam jangkauan data, jadi ini interpolasi.
:::

## Jebakan umum | Percaya terlalu jauh

:::jebakan
### Hasilnya tidak diperiksa
salah: Rumusnya memberi $-0,5$ ons, jadi beratnya $-0,5$ ons
benar: Hasil yang mustahil berarti polanya sudah tidak berlaku
### Interpolasi dikira pasti tepat
salah: 8,5 tahun di dalam jangkauan, jadi tingginya pasti 131 cm
benar: Tetap perkiraan. Data sebenarnya bisa sedikit di atas atau di bawah garis
:::

## Cek | Uji pemahamanmu

:::cek
Kadar garam sebuah tambak dicatat pada hari ke-3 sampai hari ke-15. Yang termasuk ekstrapolasi adalah memperkirakan kadarnya pada …

- [ ] hari ke-4
- [ ] hari ke-9
- [x] hari ke-20
- [ ] hari ke-14

Petunjuk: Cari hari yang berada di luar jangkauan datanya.
Pembahasan: Hari ke-20 melewati hari ke-15, data terakhir. Yang lain masih di antara hari ke-3 dan ke-15.
:::

:::cek
Garis $\hat{y} = 12 + 2,5x$ dibuat dari data $x$ antara 4 dan 10. Perkiraan $y$ untuk $x = 6$, beserta jenisnya, adalah …

- [ ] 27, ekstrapolasi
- [x] 27, interpolasi
- [ ] 15, interpolasi
- [ ] 87, ekstrapolasi

Petunjuk: Masukkan $x = 6$, lalu lihat apakah 6 ada di antara 4 dan 10.
Pembahasan: $\hat{y} = 12 + 2,5 \times 6 = 27$. Karena 6 berada di dalam jangkauan data, ini interpolasi.
:::

:::cek
Selama 6 minggu, pengikut sebuah akun naik lurus dari 100 menjadi 700 dengan $r = 0,99$. Garisnya meramalkan 52.100 pengikut setelah 10 tahun. Tanggapan yang tepat adalah …

- [ ] bisa dipercaya, karena $r$ hampir 1
- [ ] pasti salah hitung
- [ ] bisa dipercaya, karena garisnya lurus
- [x] belum bisa dipercaya, karena 10 tahun jauh di luar jangkauan data

Petunjuk: Datanya berapa lama, dan ramalannya sejauh apa?
Pembahasan: Datanya hanya 6 minggu. Tidak ada jaminan akun itu terus bertambah dengan kecepatan yang sama selama 10 tahun.
:::
