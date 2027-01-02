---
judul: Memilih dengan Data
soal: 19, 20
ringkas: Rata-rata yang sama belum tentu berarti pilihan yang sama. Tujuanmu menentukan ukuran mana yang dilihat.
pola: matematika
sampul: gambar/lapangan-basket.webp
skrip: data
---
## Teka-teki | Pilih pemain yang mana?

![Dua pemain basket memegang bola di dekat ring](gambar/lapangan-basket.webp)

Hanya satu dari dua pemain ini yang bisa masuk tim. Rata-rata keduanya sama, 10 poin per pertandingan.

:::tebak pemain
Apakah pelatih bebas memilih siapa saja?
- Ya, kemampuannya sama
- * Belum tentu, lihat sebarannya
terbukti: Yang satu bisa selalu dekat 10, yang lain kadang 2 dan kadang 20.
meleset: Rata-ratanya sama, tetapi yang satu bisa selalu dekat 10 dan yang lain kadang 2, kadang 20.
:::

## Cari polanya | Ganti targetnya

:::alat laga Enam pertandingan
Atur target poin. Bola yang terang berarti targetnya tercapai. Angkanya rekaan.
misi: aman | Cari target yang selalu dicapai P, tetapi tidak oleh Q
misi: nekat | Cari target yang hanya pernah dicapai Q
:::

## Kenapa begitu | Sebaran kecil lebih bisa ditebak

P cocok kalau tim butuh hasil yang pasti. Q cocok kalau tim sedang tertinggal jauh dan butuh kejutan. Datanya sama, keputusannya berbeda karena tujuannya berbeda.

:::svg gambar/dua-kotak.svg
Nilai dua kelas. Median N sedikit lebih tinggi, tetapi nilai M jauh lebih rapat.
:::

## Rumus dan syaratnya | Empat pertanyaan sebelum memutuskan

:::rumus Cara membandingkan dua kelompok
1. Apa tujuannya?
2. Di mana pusatnya? Lihat mean atau median.
3. Seberapa menyebar? Lihat jangkauan atau jangkauan antarkuartil.
4. Ada pencilan? Kalau ada, pakai median dan jangkauan antarkuartil.
:::

Data yang sedikit hanya memberi petunjuk. Enam pertandingan belum tentu menggambarkan satu musim.

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Rute ke sekolah
Kamu punya waktu 25 menit. Rute 1 (menit): 18, 20, 22, 20, 20. Rute 2: 10, 12, 14, 12, 42. Pilih yang mana?
1. Mean Rute 1 adalah $100 : 5 = 20$. Mean Rute 2 adalah $90 : 5 = 18$.
2. Jangkauannya $22 - 18 = 4$ dan $42 - 10 = 32$.
3. Rute 2 biasanya lebih cepat, tetapi pernah terlambat jauh. Kalau tidak boleh terlambat, pilih Rute 1.
### Dua kelas
Pakai diagram kelas M dan N di atas.
1. Median M [[72]] dan median N [[74]]
2. Jangkauan antarkuartil M $76 - 68 =$ [[8]] dan N $86 - 60 =$ [[26]]
3. Median keduanya hampir sama. Kelas N lebih butuh kelompok belajar, karena kemampuannya sangat beragam.
### Giliranmu
Lima baterai merek S bertahan 4, 16, 10, 7, dan 13 jam. Kamu butuh baterai yang bertahan paling sedikit 9 jam. Berapa persen baterai S yang memenuhi?
jawab: 60
satuan: %
keliru: 3 | Itu banyak baterainya. Ubah ke persen dari 5 baterai.
keliru: 40 | Itu yang tidak memenuhi.
bahas: Yang memenuhi 16, 10, dan 13 jam. $\frac35 = 60\%$. Mean-nya 10 jam, tetapi dua dari lima baterai tetap gagal.
:::

## Jebakan umum | Jangan berhenti di rata-rata

:::jebakan
### Memilih hanya dari mean
salah: Mean Rute 2 lebih kecil, jadi Rute 2 selalu lebih cepat
benar: Mean Rute 2 lebih kecil, tetapi pernah 42 menit
### Menyimpulkan lebih dari datanya
salah: Q pernah mencetak 20 poin, jadi besok pasti bisa lagi
benar: Q mencetak 20 poin sekali dalam enam pertandingan
Data menunjukkan yang sudah terjadi, bukan kepastian.
:::

## Cek | Uji pemahamanmu

:::cek
Kelas X punya mean 70 dan median 70. Kelas Y punya mean 70 dan median 78. Dugaan yang paling masuk akal tentang kelas Y adalah …

- [ ] semua siswanya bernilai di atas 70
- [x] ada beberapa nilai yang sangat rendah
- [ ] ada beberapa nilai yang sangat tinggi
- [ ] nilainya sama persis dengan kelas X

Petunjuk: Ke arah mana pencilan menarik mean?
Pembahasan: Paling sedikit separuh siswa bernilai 78 atau lebih, tetapi mean-nya hanya 70. Jadi ada nilai rendah yang menarik mean ke bawah.
:::

:::cek
Peserta lompat jauh lolos kalau satu lompatannya mencapai 5,8 m. Lompatan U: 5,5; 5,6; 5,5; 5,6. Lompatan V: 4,9; 5,9; 5,2; 6,0. Siapa yang lebih berpeluang lolos?

- [ ] U, karena mean-nya lebih besar
- [ ] U, karena jangkauannya lebih kecil
- [x] V, karena dua kali melewati 5,8 m
- [ ] Sama saja, karena mean-nya hampir sama

Petunjuk: Tujuannya satu lompatan terbaik, bukan hasil yang ajek.
Pembahasan: Mean U 5,55 m dan V 5,5 m, tetapi U belum pernah mencapai 5,8 m. V sudah dua kali.
:::

:::cek
Lampu merek E bertahan rata-rata 900 jam dengan jangkauan 50 jam. Merek F rata-rata 950 jam dengan jangkauan 600 jam. Sebuah gedung mengganti semua lampunya setiap 850 jam. Merek mana yang lebih cocok?

- [x] E, karena semua lampunya bertahan paling sedikit 850 jam
- [ ] F, karena rata-ratanya lebih besar
- [ ] F, karena jangkauannya lebih besar
- [ ] Sama saja, karena selisih rata-ratanya kecil

Petunjuk: Dengan jangkauan 50 jam, mungkinkah ada lampu E yang mati jauh sebelum 850 jam?
Pembahasan: Rata-rata E 900 dan data terjauhnya berselisih paling banyak 50 jam, jadi tidak ada yang kurang dari 850 jam. Lampu F bisa mati jauh lebih awal.
:::
