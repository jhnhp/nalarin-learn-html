---
judul: Mengelompokkan Data
soal: 4
ringkas: Lima puluh angka sulit dibaca sekaligus. Setelah dipilah ke lima kelas, polanya langsung kelihatan.
pola: matematika
sampul: gambar/kartu-dipilah.webp
skrip: data
---

## Teka-teki | Kebanyakan siswa butuh berapa menit?

![Kartu angka dipilah ke lima kotak berlabel 1 sampai 10, 11 sampai 20, dan seterusnya](gambar/kartu-dipilah.webp)

Lima puluh siswa mencatat waktu tempuhnya ke sekolah, dalam menit. Kalau semua angkanya dijejerkan, tidak ada yang menonjol. Karena itu angkanya dipilah dulu ke beberapa **kelas**.

:::tanya
Seberapa lebar sebaiknya setiap kelas?
:::

## Cari polanya | Terlalu sempit, terlalu lebar

:::alat kelas Ubah lebar kelasnya
Datanya tetap sama, 50 siswa. Semua angka contoh.
misi: rinci | Buat 25 kelas. Apa yang terlihat?
misi: kasar | Buat 2 kelas saja. Apa yang hilang?
misi: pas | Cari lebar yang menghasilkan 5 kelas
:::

## Kenapa begitu | Pola atau kebetulan

Kelas yang terlalu sempit memperlihatkan naik turun yang hanya kebetulan. Kelas yang terlalu lebar menyembunyikan polanya. Tidak ada satu lebar yang paling benar, tetapi semua kelas harus sama lebarnya supaya mudah dibandingkan.

| Waktu (menit) | Banyak siswa |
|:--:|:--:|
| 1–10 | 6 |
| 11–20 | 14 |
| 21–30 | 17 |
| 31–40 | 9 |
| 41–50 | 4 |

Tabel seperti ini disebut **tabel distribusi frekuensi**.

## Rumus dan syaratnya | Bagian-bagian satu kelas

:::svg gambar/tepi-kelas.svg
Tepi kelas menutup celah antara 20 dan 21.
:::

| Istilah | Untuk kelas 11–20 |
|---|---|
| Batas bawah dan batas atas | 11 dan 20 |
| Tepi bawah dan tepi atas | 10,5 dan 20,5 |
| Panjang kelas | $20,5 - 10,5 = 10$ |
| Titik tengah | $\frac{11 + 20}{2} = 15,5$ |

:::tips Ancar-ancar banyak kelas
Aturan Sturges menyarankan $k \approx 1 + 3,3 \log n$ kelas untuk $n$ data. Untuk 50 data hasilnya sekitar 7. Ini hanya titik awal, jadi boleh disesuaikan.
:::

## Contoh bertahap | Dari data ke kelas

:::bertahap
### Menentukan panjang kelas
Data terkecil 32 dan terbesar 95. Datanya akan dibagi menjadi 8 kelas.
1. Jangkauannya $95 - 32 = 63$.
2. $63 : 8 = 7,875$. Bulatkan ke **atas**, jadi panjang kelasnya 8.
3. Kelasnya 32–39, 40–47, dan seterusnya sampai 88–95.
### Tepi dan titik tengah
Sebuah tabel punya kelas 45–49.
1. Tepi bawahnya [[44,5]].
2. Tepi atasnya [[49,5]].
3. Titik tengahnya [[47]].
### Coba sendiri
Sebuah tabel punya kelas 150–157, 158–165, dan seterusnya. Berapa panjang kelasnya?
jawab: 8
keliru: 7 | $157 - 150$ belum menghitung kedua ujungnya. Pakai tepinya.
keliru: 15 | Itu dari dua kelas. Cukup satu kelas saja.
bahas: Tepinya 149,5 dan 157,5, jadi panjangnya $157,5 - 149,5 = 8$.
:::

## Jebakan umum | Celah dan tumpang tindih

:::jebakan
### Panjang kelas dihitung dari batasnya
salah: 20 dikurangi 11 adalah 9, jadi panjang kelas 11–20 adalah 9
benar: Panjangnya $20,5 - 10,5 = 10$
Di dalam kelas itu ada sepuluh bilangan: 11, 12, sampai 20.
### Satu angka masuk ke dua kelas
salah: Kelas 10–20, lalu 20–30
benar: Kelas 10–19, lalu 20–29
Kalau tumpang tindih, data 20 bisa terhitung dua kali.
:::

## Cek | Uji pemahamanmu

:::cek
Tepi atas kelas 36–42 adalah …

- [ ] 41,5
- [ ] 42
- [x] 42,5
- [ ] 43

Petunjuk: Kelas berikutnya mulai dari 43. Tepinya di tengah-tengah.
Pembahasan: Tepi atas adalah batas atas ditambah 0,5, jadi 42,5.
:::

:::cek
Titik tengah kelas 120–129 adalah …

- [ ] 124
- [x] 124,5
- [ ] 125
- [ ] 129,5

Petunjuk: Jumlahkan kedua batasnya, lalu bagi dua.
Pembahasan: $\frac{120 + 129}{2} = 124,5$.
:::

:::cek
Enam puluh nilai ujian dikelompokkan menjadi dua kelas saja. Akibat yang paling mungkin adalah …

- [x] pola persebaran nilainya tidak terlihat
- [ ] jumlah datanya berkurang
- [ ] rata-ratanya menjadi nol
- [ ] setiap kelas berisi tepat 30 data

Petunjuk: Bandingkan dengan alat di atas saat kelasnya tinggal dua.
Pembahasan: Nilai yang jauh berbeda masuk ke kelas yang sama, jadi bentuk sebarannya hilang. Jumlah datanya tetap 60.
:::
