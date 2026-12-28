---
judul: Korelasi Bukan Sebab
soal: 13 | 18 | 13
ringkas: Di Eropa, negara yang bangaunya banyak juga punya banyak bayi. Datanya sungguhan. Kesimpulannya yang harus hati-hati.
pola: matematika
sampul: gambar/sarang-bangau.webp
skrip: bivariat
---

## Teka-teki | Benarkah bangau mengantar bayi?

![Bangau putih berdiri di sarangnya di atas cerobong rumah](gambar/sarang-bangau.webp)

Dongeng Eropa bercerita bahwa bayi diantar burung bangau. Seorang peneliti memeriksa [data 17 negara](https://doi.org/10.1111/1467-9639.00013). Ternyata makin banyak bangaunya, makin banyak bayi yang lahir.

:::tebak sebab-bangau
Apa penjelasan yang paling masuk akal?
- * Ada hal ketiga yang membuat keduanya banyak
- Bangau memang mengantar bayi
- Datanya pasti salah hitung
terbukti: Hal ketiganya luas negara. Buktikan dengan alat di bawah.
meleset: Datanya benar dan bangau tidak mengantar bayi. Ada hal ketiga yang memengaruhi keduanya. Cari dengan alat di bawah.
:::

## Cari polanya | Temukan hal ketiganya

:::alat bangau Tujuh belas negara Eropa
misi: luas | Buka kedua diagram yang memuat luas negara
misi: adil | Bandingkan semua negara per 1.000 km²
:::

## Kenapa begitu | Yang tersembunyi di belakang

Negara yang luas punya lebih banyak tempat untuk bangau, dan juga lebih banyak penduduk. Luas negara di sini disebut **variabel tersembunyi**. Setelah luasnya disamakan, korelasi positifnya hilang.

:::svg gambar/empat-penjelasan.svg
Kalau X dan Y berkorelasi, ada empat kemungkinan penjelasannya.
:::

## Rumus dan syaratnya | Cara membuktikan sebab

Hubungan **sebab-akibat** berarti mengubah yang satu membuat yang lain ikut berubah. Korelasi atau asosiasi saja belum membuktikannya. Yang paling kuat adalah percobaan.

:::alur Percobaan yang adil
Kumpulkan orang yang bersedia
**Bagi menjadi dua kelompok secara acak**
Satu kelompok diberi obat, satu lagi diberi plasebo
Bandingkan hasil kedua kelompok
:::

Karena dibagi acak, kedua kelompok mirip dalam hal lainnya. **Plasebo** bentuknya mirip obat, tetapi tidak berisi obat.

## Contoh bertahap | Sepatu besar, membaca cepat?

:::bertahap
### Yang bersepatu kecil
Kecepatan membaca anak SD dicatat (contoh). Yang bersepatu kecil 10 anak: 8 anak kelas 1 membaca 40 kata per menit, dan 2 anak kelas 6 membaca 120 kata per menit. Berapa rata-ratanya?
1. Jumlahnya $8 \times 40 + 2 \times 120 = 560$ kata.
2. Dibagi 10 anak: $\frac{560}{10} = 56$ kata per menit.
### Yang bersepatu besar
Yang bersepatu besar juga 10 anak: 2 anak kelas 1 membaca 40 kata per menit, dan 8 anak kelas 6 membaca 120 kata per menit.
1. Jumlahnya $2 \times 40 + 8 \times 120 =$ [[1.040]] kata.
2. Rata-ratanya [[104]] kata per menit.
3. Selisihnya dengan yang bersepatu kecil [[48]] kata per menit. Apakah sepatu besar membuat anak cepat membaca?
### Kelasnya disamakan
Sekarang bandingkan hanya anak kelas 6. Berapa selisih rata-rata yang bersepatu besar dan yang bersepatu kecil?
jawab: 0
satuan: kata per menit
keliru: 48 | Itu kalau semua kelas dicampur. Lihat hanya anak kelas 6.
keliru: 80 | Itu selisih kelas 6 dan kelas 1, bukan selisih ukuran sepatunya.
bahas: Keduanya 120 kata per menit, jadi selisihnya 0. Yang berpengaruh umurnya, bukan sepatunya.
:::

## Jebakan umum | Terlalu cepat menunjuk sebabnya

:::jebakan
### Sebab dan akibat tertukar
salah: Makin banyak payung yang dibuka, makin deras hujannya, jadi payung mendatangkan hujan
benar: Hujan membuat orang membuka payung
### Korelasi dianggap tidak berguna
salah: Korelasi bukan bukti sebab, jadi tidak ada gunanya
benar: Korelasi tetap bisa dipakai untuk memperkirakan, dan menunjukkan apa yang perlu diuji
:::

## Cek | Uji pemahamanmu

:::cek
Siswa yang rumahnya penuh buku cenderung bernilai tinggi. Sebuah program membagikan 50 buku ke setiap rumah, tetapi nilai siswanya tidak berubah. Kemungkinan terbaik adalah …

- [ ] bukunya terlalu sedikit untuk dihitung
- [ ] korelasi awalnya salah hitung
- [x] ada variabel tersembunyi, misalnya kebiasaan membaca di keluarga
- [ ] nilai yang tinggi membuat buku bertambah

Petunjuk: Apa yang membuat sebuah rumah penuh buku sekaligus membuat anaknya rajin belajar?
Pembahasan: Keluarga yang gemar membaca membeli banyak buku dan membiasakan anaknya belajar. Menambah buku saja tidak mengubah kebiasaannya.
:::

:::cek
Makin banyak dokter yang menangani seorang pasien, makin lama pasien itu dirawat. Penjelasan yang paling masuk akal adalah …

- [ ] dokter sengaja memperlama perawatan
- [ ] lama perawatan membuat dokter bertambah pintar
- [ ] keduanya tidak berkorelasi
- [x] penyakit yang berat membutuhkan banyak dokter dan perawatan yang lama

Petunjuk: Cari hal ketiga yang memengaruhi keduanya.
Pembahasan: Beratnya penyakit adalah variabel tersembunyi. Mengurangi dokter tidak akan membuat pasien cepat sembuh.
:::

:::cek
Cara terbaik untuk membuktikan bahwa pupuk baru menyebabkan panen lebih banyak adalah …

- [x] membagi petak secara acak, lalu memberi pupuk ke separuhnya
- [ ] memberi pupuk ke petak yang paling subur
- [ ] membandingkan panen tahun ini dengan tahun lalu
- [ ] bertanya kepada petani yang memakai pupuk itu

Petunjuk: Hal lain, seperti kesuburan dan cuaca, harus sama di kedua kelompok.
Pembahasan: Pembagian acak membuat kedua kelompok petak mirip, jadi perbedaan panennya berasal dari pupuk.
:::
