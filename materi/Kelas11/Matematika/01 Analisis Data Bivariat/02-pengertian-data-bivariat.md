---
judul: Data Bivariat
soal: 2 | 2
ringkas: Dari panjang jejak kaki, tinggi pemiliknya bisa diperkirakan. Syaratnya, kedua ukuran itu pernah dicatat dari orang yang sama.
pola: matematika
sampul: gambar/jejak-pasir.webp
skrip: bivariat
---

## Teka-teki | Setinggi apa pemilik jejak ini?

![Sederet jejak kaki di pasir pantai, dengan penggaris di samping salah satunya](gambar/jejak-pasir.webp)

Penyelidik bisa memperkirakan tinggi seseorang dari panjang telapaknya. [Rumusnya](https://pmc.ncbi.nlm.nih.gov/articles/PMC3227567) dibuat dari data banyak orang.

:::tebak dua-daftar
Kamu punya daftar tinggi sepuluh siswa dan daftar panjang telapak sepuluh siswa itu, tetapi namanya hilang. Bisakah hubungannya dicari?
- Bisa, karena banyak datanya sama
- Bisa, asalkan kedua daftarnya diurutkan
- * Tidak bisa, karena pasangannya tidak diketahui
terbukti: Hubungannya hanya terlihat kalau kita tahu telapak ini milik tinggi yang mana.
meleset: Tidak bisa. Kita harus tahu telapak ini milik tinggi yang mana.
:::

## Cari polanya | Pilih dua catatan

:::alat pasang Sepuluh siswa, empat catatan
Pilih dua catatan, lalu lihat gambar yang cocok. Semua datanya contoh.
misi: angka | Pasangkan dua data numerikal
misi: label | Pasangkan dua data kategorikal
misi: campur | Pasangkan data numerikal dengan data kategorikal
:::

## Kenapa begitu | Selalu berpasangan

Kalau yang dicatat hanya tinggi badan, datanya **univariat**: satu variabel. Kalau dari setiap siswa dicatat tinggi dan panjang telapaknya, datanya **bivariat**.

:::definisi Data bivariat
Data dari dua variabel yang dicatat pada setiap orang atau benda yang sama.
:::

Dengan data bivariat kita bisa mencari hubungan antara kedua variabel. Hubungan itu disebut **asosiasi**.

## Rumus dan syaratnya | Tiga macam pasangan

:::svg gambar/tiga-pasangan.svg
Jenis datanya menentukan gambar yang dipakai.
:::

| Pasangannya | Yang dibandingkan |
|---|---|
| Kategorikal dan kategorikal | Banyak orang di setiap sel tabel silang |
| Kategorikal dan numerikal | Median dan sebaran setiap kelompok, dengan [box plot](/Kelas10/Matematika/06 Representasi dan Interpretasi Data#diagram-kotak-garis-dan-pencilan) |
| Numerikal dan numerikal | Arah titik-titik di diagram pencar |

Bab ini membahas pasangan pertama dan ketiga.

## Contoh bertahap | Dari catatan klinik hewan

:::bertahap
### Umur dan berat
Klinik mencatat jenis hewan, umur, berat, dan warna bulu setiap pasien. Dokter ingin tahu apakah kucing yang lebih tua cenderung lebih berat. Data mana yang dipakai, dan gambarnya apa?
1. Yang ditanyakan umur dan berat, keduanya dari kucing yang sama.
2. Umur dan berat sama-sama numerikal.
3. Gambarnya **diagram pencar**, satu titik untuk setiap kucing.
### Jenis hewan dan warna bulu
Dokter juga ingin tahu apakah warna bulu berbeda antara kucing dan anjing.
1. Jenis hewan termasuk data [[kategorikal]].
2. Warna bulu termasuk data [[kategorikal]].
3. Jadi datanya diringkas dalam tabel [[silang|kontingensi]].
### Pasangan yang hilang
Pelatih mengukur tinggi 14 pemain. Saat lompatan mereka diukur, 2 pemain tidak hadir. Berapa titik yang bisa digambar di diagram pencarnya?
jawab: 12
satuan: titik
keliru: 14 | Dua pemain tidak punya data lompatan, jadi tidak punya pasangan.
keliru: 26 | Satu titik memuat dua data dari satu pemain.
keliru: 24 | Satu titik memuat dua data dari satu pemain.
bahas: Hanya $14 - 2 = 12$ pemain yang punya kedua datanya. Satu pemain menjadi satu titik.
:::

## Jebakan umum | Dua daftar belum tentu berpasangan

:::jebakan
### Datanya dari orang yang berbeda
salah: Tinggi siswa kelas A dipasangkan dengan panjang telapak siswa kelas B
benar: Tinggi dan panjang telapak dicatat dari siswa yang sama
### Dua angka dari satu variabel
salah: Tinggi siswa laki-laki dan tinggi siswa perempuan adalah dua variabel numerikal
benar: Variabelnya jenis kelamin (kategorikal) dan tinggi (numerikal)
:::

## Cek | Uji pemahamanmu

:::cek
Data yang termasuk bivariat adalah …

- [ ] jarak rumah 30 siswa ke sekolah
- [x] jarak rumah dan lama perjalanan dari 30 siswa yang sama
- [ ] jarak rumah siswa kelas A dan lama perjalanan siswa kelas B
- [ ] rata-rata jarak rumah di 30 sekolah

Petunjuk: Cari dua hal yang dicatat dari setiap orang yang sama.
Pembahasan: Setiap siswa punya dua data yang berpasangan. Pilihan kelas A dan kelas B juga memuat dua data, tetapi orangnya berbeda.
:::

:::cek
Peneliti ingin membandingkan lama tidur siswa yang tinggal di asrama dan yang tinggal di rumah. Pasangan datanya adalah …

- [x] kategorikal dan numerikal
- [ ] kategorikal dan kategorikal
- [ ] numerikal dan numerikal
- [ ] univariat

Petunjuk: Tempat tinggal berupa kelompok. Lama tidur berupa apa?
Pembahasan: Tempat tinggal termasuk kategorikal dan lama tidur termasuk numerikal. Gambarnya dua box plot yang berdampingan.
:::

:::cek
Diagram pencar memuat 25 titik tentang panjang sungai dan luas daerah alirannya. Artinya …

- [ ] ada 50 sungai yang diukur
- [ ] ada 25 pasang sungai yang dibandingkan
- [ ] setiap sungai punya 25 data
- [x] ada 25 sungai, masing-masing punya dua data

Petunjuk: Satu titik mewakili satu benda.
Pembahasan: Setiap titik mewakili satu sungai: panjangnya ke kanan, luas daerah alirannya ke atas.
:::
