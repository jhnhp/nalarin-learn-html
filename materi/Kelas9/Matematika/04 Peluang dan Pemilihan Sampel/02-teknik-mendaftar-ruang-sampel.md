---
judul: Mendaftar Tanpa Terlewat
soal: 2
ringkas: Gembok sepeda punya tiga cincin angka, dan kodenya terlupa. Berapa kode yang harus dicoba?
pola: matematika
sampul: gambar/gembok-sepeda.webp
skrip: peluang
---
## Teka-teki | Kode gembok yang terlupa

![Gembok sepeda dengan tiga cincin angka](gambar/gembok-sepeda.webp)

Setiap cincin berisi angka 0 sampai 9. Kodenya terdiri atas tiga angka.

:::tebak kode
Berapa kode yang mungkin?
- 30
- 300
- * 1.000
terbukti: Kodenya dari 000 sampai 999. Kalau satu kode dicoba selama 3 detik, semuanya selesai dalam 50 menit.
meleset: Setiap angka di cincin pertama berpasangan dengan semua angka di cincin kedua dan ketiga: $10 \times 10 \times 10 = 1.000$. Kodenya dari 000 sampai 999.
:::

## Cari polanya | Pohon yang terus bercabang

:::alat pohon Tambah satu tahap
Setiap tahap baru membuat semua ujungnya bercabang lagi.
misi: enam | Buat percobaan dengan 6 hasil
misi: delapan | Buat percobaan dengan 8 hasil
misi: duabelas | Buat percobaan dengan 12 hasil
:::

## Kenapa begitu | Satu baris untuk setiap hasil pertama

:::svg gambar/tabel-silang.svg
Koin dilempar, lalu roda diputar. Tabelnya punya 2 baris dan 3 kolom, jadi ada 6 hasil.
:::

Tabel cocok untuk dua tahap. Untuk tiga tahap atau lebih, pakai diagram pohon atau daftar yang urut.

## Rumus dan syaratnya | Kalikan pilihan setiap tahap

:::rumus Banyak hasil beberapa tahap
$$n(S) = p \times q \times r$$
$p$, $q$, dan $r$ adalah banyak pilihan di tahap pertama, kedua, dan ketiga. Syaratnya, banyak pilihan di setiap tahap tetap sama, apa pun hasil tahap sebelumnya.
:::

## Contoh bertahap | Pertandingan, kode, dan nomor antrean

:::bertahap
### Dua pertandingan
Sebuah tim bertanding dua kali. Hasilnya bisa menang (M), seri (S), atau kalah (K). Daftarkan semua kemungkinannya.
1. Mulai dari menang di pertandingan pertama: MM, MS, MK.
2. Lalu seri di pertandingan pertama: SM, SS, SK.
3. Terakhir kalah di pertandingan pertama: KM, KS, KK.
4. Semuanya $3 \times 3 = 9$ hasil.
### Kode dengan huruf berbeda
Kode dua huruf disusun dari P, Q, R, dan T. Kedua hurufnya harus berbeda. Berapa banyak kodenya?
1. Huruf pertama punya [[4]] pilihan.
2. Huruf kedua tinggal punya [[3]] pilihan, apa pun huruf pertamanya.
3. Banyak kodenya $4 \times 3 = {}$ [[12]].
### Giliranmu
Nomor antrean terdiri atas satu huruf dari A sampai E, lalu dua angka dari 0 sampai 9. Berapa nomor yang bisa dibuat?
jawab: 500
keliru: 25 | Pilihan setiap tahap dikalikan, bukan dijumlahkan.
keliru: 450 | Angka yang sama boleh dipakai dua kali.
bahas: Hurufnya punya 5 pilihan dan setiap angkanya punya 10 pilihan, jadi $5 \times 10 \times 10 = 500$.
:::

## Jebakan umum | Urutan dan cara menghitungnya

:::jebakan
### Urutannya diabaikan
salah: Dua koin punya 3 hasil: dua angka, dua gambar, dan satu-satu
benar: Dua koin punya 4 hasil: AA, AG, GA, dan GG
Koin pertama angka dan koin kedua gambar tidak sama dengan kebalikannya.
### Pilihannya dijumlahkan
salah: 3 baju dan 4 celana menghasilkan 7 setelan
benar: 3 baju dan 4 celana menghasilkan 12 setelan
Setiap baju bisa dipasangkan dengan keempat celana.
:::

## Cek | Uji pemahamanmu

:::cek
Dari rumah ke sekolah ada 5 jalan. Kamu pergi lewat satu jalan, lalu pulang lewat jalan yang lain. Banyak pasangan jalan yang mungkin adalah …

- [ ] 9
- [ ] 10
- [x] 20
- [ ] 25

Petunjuk: Jalan pulang tidak boleh sama dengan jalan pergi.
Pembahasan: Jalan pergi punya 5 pilihan. Jalan pulang tinggal punya 4 pilihan, jadi $5 \times 4 = 20$.
:::

:::cek
Empat soal benar-salah dijawab semuanya. Banyak susunan jawaban yang mungkin adalah …

- [ ] 4
- [ ] 6
- [ ] 8
- [x] 16

Petunjuk: Setiap soal punya 2 pilihan jawaban.
Pembahasan: $2 \times 2 \times 2 \times 2 = 16$ susunan.
:::

:::cek
Diagram pohon sebuah percobaan dua tahap punya 15 ujung. Tahap pertamanya punya 3 hasil. Banyak hasil di tahap keduanya adalah …

- [x] 5
- [ ] 12
- [ ] 18
- [ ] 45

Petunjuk: Setiap hasil tahap pertama bercabang sama banyak.
Pembahasan: $3 \times 5 = 15$, jadi tahap keduanya punya 5 hasil.
:::
