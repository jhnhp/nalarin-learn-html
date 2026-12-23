---
judul: Diagram Pencar
soal: 19, 20
ringkas: Kalau dua hal naik bersama, titik-titiknya membentuk arah. Garis di antaranya bisa dipakai untuk memperkirakan.
pola: matematika
sampul: gambar/warung-es-teh.webp
skrip: data
---

## Teka-teki | Berapa gelas untuk besok?

![Warung es teh pada siang hari, dengan enam gelas di meja dan termometer di tiangnya](gambar/warung-es-teh.webp)

Seorang penjual mencatat suhu siang dan banyak es teh yang terjual selama sembilan hari. Semua angka contoh.

| Suhu (°C) | 26 | 27 | 28 | 29 | 30 | 31 | 32 | 33 | 34 |
|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| Gelas | 22 | 25 | 30 | 31 | 38 | 40 | 47 | 49 | 55 |

:::tanya
Kalau besok 35 °C, berapa gelas yang sebaiknya disiapkan?
:::

## Cari polanya | Tarik garis di tengahnya

:::alat pencar Es teh dan suhu
Garis jingga menunjukkan jarak setiap titik ke garismu.
misi: pas | Atur garisnya sampai jumlah jaraknya paling banyak 12
misi: ramal | Pakai garis itu untuk membaca perkiraan di 35 °C
:::

## Kenapa begitu | Arah dan kerapatannya

Setiap titik mewakili satu hari: suhu ke kanan, penjualan ke atas. Kalau titik-titiknya mengikuti satu arah, kedua hal itu **berkorelasi**. Makin rapat titiknya di sekitar garis, makin kuat korelasinya.

:::alat korelasi Dari negatif sampai positif
misi: negatif | Buat korelasi negatif yang kuat
misi: nol | Buat titik-titiknya tidak punya arah
:::

## Rumus dan syaratnya | Tiga jenis arah

| Korelasi | Artinya | Contoh |
|---|---|---|
| Positif | $x$ naik, $y$ cenderung naik | Suhu dan es teh yang terjual |
| Negatif | $x$ naik, $y$ cenderung turun | Suhu dan jaket yang terjual |
| Tidak ada | $y$ tidak mengikuti $x$ | Nomor rumah dan tinggi badan |

:::awas Bersama belum tentu menyebabkan
Halaman 215 buku langsung menyimpulkan sebab-akibat dari korelasi. Diagram pencar belum cukup untuk itu. Dua hal bisa naik bersama karena dipengaruhi hal ketiga.
:::

## Contoh bertahap | Membaca titik-titiknya

:::bertahap
### Jenis korelasinya
Lihat tabel es teh di atas.
1. Suhu naik dari 26 sampai 34 °C.
2. Penjualannya naik dari 22 sampai 55 gelas, dan setiap hari yang lebih panas penjualannya lebih banyak.
3. Jadi korelasinya positif dan kuat.
### Sebagian titik saja
Berapa rata-rata penjualan pada hari yang suhunya paling sedikit 33 °C?
1. Harinya bersuhu 33 °C dan [[34]] °C.
2. Penjualannya 49 dan [[55]] gelas.
3. Rata-ratanya [[52]] gelas.
### Memakai persamaan garisnya
Garis yang mewakili titik-titik itu $y = 4x - 83$. Berapa perkiraan penjualan di 35 °C?
jawab: 57
satuan: gelas
keliru: 140 | 140 baru $4 \times 35$. Kurangi dengan 83.
keliru: 55 | 55 adalah penjualan di 34 °C.
bahas: $4 \times 35 - 83 = 57$ gelas.
:::

## Jebakan umum | Terlalu cepat menyimpulkan

:::jebakan
### Korelasi dianggap sebab
salah: Penjualan es teh naik saat pemakaian kipas naik, jadi es teh membuat orang memakai kipas
benar: Keduanya naik karena cuacanya panas
### Memperkirakan terlalu jauh dari datanya
salah: Menurut garisnya, di 10 °C akan terjual $-43$ gelas
benar: Garis itu hanya berlaku di sekitar 26 sampai 34 °C
:::

## Cek | Uji pemahamanmu

:::cek
Makin tinggi suatu tempat, makin rendah suhu udaranya. Diagram pencarnya menunjukkan …

- [ ] korelasi positif
- [ ] tidak ada korelasi
- [x] korelasi negatif
- [ ] garis yang mendatar

Petunjuk: Yang satu naik, yang lain turun.
Pembahasan: Ketinggian naik sementara suhunya turun, jadi arahnya berlawanan. Itu korelasi negatif.
:::

:::cek
Hubungan antara nomor sepatu dan nilai Matematika siswa di satu kelas SMA kemungkinan besar …

- [x] tidak berkorelasi
- [ ] berkorelasi positif kuat
- [ ] berkorelasi negatif kuat
- [ ] membentuk satu garis lurus

Petunjuk: Apakah nilai seseorang mengikuti ukuran kakinya?
Pembahasan: Tidak ada alasan nilai mengikuti ukuran sepatu, jadi titik-titiknya menyebar tanpa arah.
:::

:::cek
Kota yang petugas pemadamnya lebih banyak ternyata mengalami lebih banyak kebakaran. Kesimpulan yang paling tepat adalah …

- [ ] petugas pemadam menyebabkan kebakaran
- [ ] mengurangi petugas akan mengurangi kebakaran
- [ ] kedua hal itu tidak berkorelasi
- [x] keduanya mungkin sama-sama dipengaruhi besarnya kota

Petunjuk: Cari hal ketiga yang memengaruhi keduanya.
Pembahasan: Kota besar punya lebih banyak bangunan dan juga lebih banyak petugas. Korelasinya ada, tetapi yang satu tidak menyebabkan yang lain.
:::
