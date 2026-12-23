---
judul: Histogram dan Poligon
soal: 3, 5
ringkas: Batangnya sengaja dibuat saling menempel, karena yang di bawahnya adalah garis bilangan.
pola: matematika
sampul: gambar/balok-histogram.webp
skrip: data
---

## Teka-teki | Kenapa saling menempel?

![Balok kayu berwarna ditumpuk menjadi lima kolom yang saling menempel](gambar/balok-histogram.webp)

Lima tumpukan ini menggambarkan 25 data, satu balok untuk satu data. Tidak ada celah di antara tumpukannya.

:::tebak menempel
Data apa yang cocok digambar seperti ini?
- Makanan kesukaan siswa
- * Tinggi badan siswa
- Merek sepatu siswa
terbukti: Tinggi badan adalah angka yang bersambung, jadi kelasnya berurutan tanpa celah.
meleset: Yang cocok tinggi badan. Angkanya bersambung, jadi kelasnya berurutan tanpa celah. Makanan dan merek tidak punya urutan seperti itu.
:::

## Cari polanya | Ubah tinggi batangnya

:::alat batang Bangun histogrammu
misi: poligon | Tampilkan poligon frekuensinya
misi: duapuluh | Buat frekuensi relatif kelas 41–50 tepat 20%
misi: ekor | Buat batangnya makin pendek dari kiri ke kanan
:::

## Kenapa begitu | Di bawahnya garis bilangan

Kelas 11–20 berakhir di 20,5, dan kelas 21–30 mulai di 20,5 juga. Karena itu batangnya bertemu, dan urutannya tidak boleh ditukar.

| | Histogram | Diagram batang |
|---|---|---|
| Datanya | Angka yang dikelompokkan | Kategori |
| Celah antarbatang | Tidak ada | Ada |
| Urutan batang | Tetap | Boleh ditukar |

**Poligon frekuensi** menghubungkan titik tengah puncak setiap batang, lalu turun ke nol di kedua ujungnya. Dua poligon mudah dibandingkan dalam satu gambar.

## Rumus dan syaratnya | Kalau jumlah datanya berbeda

:::rumus Frekuensi relatif
$$\text{frekuensi relatif} = \frac{\text{frekuensi kelas}}{\text{jumlah data}} \times 100\%$$
:::

Pakai persen untuk membandingkan dua kelompok yang jumlah anggotanya tidak sama. Jumlah semua persennya harus 100%.

## Contoh bertahap | Dari frekuensi ke persen

:::bertahap
### Satu kelas
Dari 50 siswa, 17 siswa butuh 21 sampai 30 menit ke sekolah. Berapa frekuensi relatifnya?
1. Bagi dengan jumlah data: $17 : 50 = 0,34$.
2. Kalikan 100%, jadi frekuensi relatifnya 34%.
### Membandingkan dua kelas
Di X-A, 8 dari 32 siswa membawa bekal. Di X-B, 9 dari 40 siswa. Kelas mana yang bagiannya lebih besar?
1. X-A: $\frac{8}{32} \times 100\% =$ [[25]]%
2. X-B: $\frac{9}{40} \times 100\% =$ [[22,5]]%
3. Bagian yang lebih besar ada di X-[[A]], walaupun siswanya lebih sedikit.
### Dari persen ke frekuensi
Frekuensi relatif sebuah kelas 15% dan jumlah datanya 80. Berapa frekuensinya?
jawab: 12
keliru: 15 | 15 adalah persennya. Hitung 15% dari 80.
keliru: 65 | Yang dicari 15% dari 80, bukan selisihnya.
bahas: $0,15 \times 80 = 12$ data.
:::

## Jebakan umum | Membandingkan yang tidak setara

:::jebakan
### Membandingkan frekuensi dari kelompok berbeda ukuran
salah: 45 dari 180 lebih banyak daripada 40 dari 125
benar: 45 dari 180 adalah 25%, sedangkan 40 dari 125 adalah 32%
### Memberi celah di histogram
salah: Batang 11–20 dan 21–30 diberi jarak supaya rapi
benar: Kedua batang bertemu di 20,5
Celah di histogram berarti ada kelas yang kosong.
:::

## Cek | Uji pemahamanmu

:::cek
Data yang cocok digambar dengan histogram adalah …

- [ ] warna motor yang lewat
- [ ] nama kota kelahiran siswa
- [ ] jenis olahraga yang diikuti
- [x] berat 100 buah mangga

Petunjuk: Cari data berupa angka yang bisa dikelompokkan berurutan.
Pembahasan: Berat adalah angka yang bersambung. Tiga yang lain berupa kategori, jadi memakai diagram batang.
:::

:::cek
Sebuah histogram memuat 60 data. Kelas tertingginya berisi 21 data. Frekuensi relatif kelas itu adalah …

- [x] 35%
- [ ] 21%
- [ ] 39%
- [ ] 60%

Petunjuk: Bagi 21 dengan 60.
Pembahasan: $\frac{21}{60} \times 100\% = 35\%$.
:::

:::cek
Titik poligon frekuensi untuk kelas 31–40 diletakkan di atas angka …

- [ ] 30,5
- [x] 35,5
- [ ] 31
- [ ] 40,5

Petunjuk: Poligon memakai titik tengah kelas.
Pembahasan: Titik tengahnya $\frac{31 + 40}{2} = 35,5$. Angka 30,5 dan 40,5 adalah tepi kelasnya.
:::
