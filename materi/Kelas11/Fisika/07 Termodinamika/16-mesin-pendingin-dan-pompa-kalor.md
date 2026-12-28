---
judul: Mesin Pendingin dan Pompa Kalor
soal: 17, 18 | 17, 18 | 5, 14
ringkas: Dapur panas, jadi pintu kulkas dibuka lebar-lebar. Dapurnya jadi dingin atau malah makin panas?
pola: sains
sampul: gambar/kulkas-terbuka.webp
skrip: termo
---
## Masalah | Kulkas yang dibuka lebar

![Seorang anak duduk di depan kulkas yang terbuka di dapur, pada siang hari yang terik](gambar/kulkas-terbuka.webp)

Siang ini dapur panas sekali. Pintu kulkas dibuka, lalu udara dingin terasa di wajah.

:::tanya
Kalau pintunya dibiarkan terbuka seharian, apakah dapurnya ikut dingin?
:::

## Tebak dulu | Dapur dengan kulkas terbuka

:::tebak kulkas-terbuka
Pintu dan jendela dapur ditutup rapat. Kulkasnya menyala terus dengan pintu terbuka. Setelah beberapa jam, suhu dapur …
- turun
- * naik
- tetap
terbukti: Dapurnya malah makin panas. Cari penyebabnya di punggung kulkas.
meleset: Suhunya naik. Penyebabnya ada di punggung kulkas.
:::

## Simulasi | Ke mana kalornya pergi?

:::alat kulkas Kulkas yang dibelah
Jalankan mesinnya dan ikuti bulatan jingganya. Setiap bulatan adalah 50 J kalor.
misi: dingin | Dengan pintu tertutup, dinginkan isi kulkas sampai 4 °C
misi: buka | Buka pintunya, lalu jalankan tiga siklus
misi: tepat | Pintu terbuka: buat energi dapur bertambah tepat 400 J
:::

## Konsep dan contoh | Memindahkan kalor ke tempat yang lebih panas

Kalor tidak pernah mengalir sendiri dari dingin ke panas. Kompresor harus melakukan usaha $W$, dan usaha itu ikut dilepas sebagai kalor.

:::svg gambar/aliran-pendingin.svg
Mesinnya sama. Yang berbeda hanya kalor mana yang kita cari.
:::

:::rumus Koefisien performa (COP)
$$W = Q_h - Q_c$$
COP membandingkan kalor yang dicari dengan usaha yang dibayar. Untuk kulkas dan AC:
$$COP_R = \frac{Q_c}{W}$$
Untuk pompa kalor:
$$COP_{hp} = \frac{Q_h}{W} = COP_R + 1$$
:::

:::alat pompa AC atau pompa kalor?
Ubah suhu kamar dan suhu di luar. Alat ini memakai mesin ideal, yaitu mesin Carnot yang dibalik.
misi: hangat | Buat mesinnya menghangatkan kamar
misi: banding | Di luar 35 °C. Bandingkan kamar 16 °C dengan kamar 25 °C
misi: besar | Buat 100 J listrik memindahkan lebih dari 5.000 J
:::

:::rumus COP terbesar
Batasnya ditentukan oleh kedua suhu, dalam kelvin:
$$COP_R = \frac{T_c}{T_h - T_c}$$
$$COP_{hp} = \frac{T_h}{T_h - T_c}$$
Makin kecil beda suhunya, makin sedikit listrik yang diperlukan.
:::

:::info Catatan buku
Halaman 202 menyebut hasil mesin pendingin sebagai kalor yang dibuang. Yang dicari sebenarnya $Q_c$, kalor yang diambil dari ruang dingin. Di Gambar 7.33, tempat yang bawah seharusnya $T_c$, dan panah siklus mesin pendingin berlawanan arah jarum jam.

Buku lain menyebut COP koefisien kinerja atau koefisien performansi.
:::

:::bertahap
### Kulkas selama satu menit
Dalam 1 menit, kulkas mengambil 16.800 J dari dalam dan melepas 21.600 J ke dapur.
1. $W = 21.600 - 16.800 = 4.800$ J
2. Daya listriknya $P = \frac{4.800}{60} = 80$ W.
3. $COP_R = \frac{16.800}{4.800} = 3,5$
### Pompa kalor
Setiap detik, sebuah pompa kalor memakai listrik 800 J dan mengambil 2.400 J dari udara luar.
1. $Q_h =$ [[3200|3.200]] J, dari $2.400 + 800$
2. $COP_{hp} = \frac{3.200}{800} =$ [[4]]
3. Pemanas listrik biasa hanya memberi [[800]] J dengan listrik yang sama.
### Freezer ideal
Suhu di dalam freezer −13 °C dan suhu dapur 27 °C. Berapa COP terbesar yang mungkin?
jawab: 6,5
keliru: 7,5 | Itu COP pompa kalor. Untuk freezer, pembilangnya $T_c$.
keliru: -0,325 | Ubah dulu kedua suhunya ke kelvin.
keliru: 0,325 | Ubah dulu kedua suhunya ke kelvin.
bahas: $T_c = 260$ K dan $T_h = 300$ K, jadi $COP_R = \frac{260}{300 - 260} = 6,5$.
:::

:::jebakan
### COP bukan efisiensi
salah: COP 4 mustahil, karena efisiensi tidak bisa lebih dari 100%.
benar: COP boleh lebih dari 1. Mesin ini memindahkan kalor yang sudah ada, bukan membuatnya dari listrik.
:::

## Di dunia nyata | Mesin yang sama di mana-mana

![Rumah kayu bersalju dengan jendela terang dan unit luar pompa kalor di dindingnya](gambar/rumah-salju.webp "Unit luar ini mengambil kalor dari udara bersalju, lalu melepasnya di dalam rumah.")

:::nyata
### Menghangatkan rumah di musim dingin
ikon: salju
Di Norwegia, [60% bangunan memakai pompa kalor](https://www.iea.org/reports/the-future-of-heat-pumps/executive-summary). Udara 0 °C pun masih punya energi dalam yang bisa diambil.
### Mengatur suhu AC
ikon: awan-matahari
Makin kecil beda suhu kamar dengan suhu di luar, [makin murah biaya mendinginkannya](https://www.energy.gov/node/369205).
### Punggung kulkas
ikon: termometer
Beri jarak antara kulkas dan dinding. Kalor dari pipa di punggungnya, yaitu **kondensor**, harus bisa lepas ke udara.
:::

## Cek | Uji pemahamanmu

:::cek
Setiap siklus, kulkas mengambil 240 J dari dalam dengan listrik 60 J. Kalor yang dilepas ke dapur …

- [ ] 180 J
- [x] 300 J
- [ ] 240 J
- [ ] 60 J

Petunjuk: Listriknya ikut menjadi kalor.
Pembahasan: $Q_h = Q_c + W = 240 + 60 = 300$ J.
:::

:::cek
Sebuah AC berdaya 500 W punya COP 3,2. Setiap detik, kalor yang diambil dari kamar …

- [ ] 156 J
- [ ] 500 J
- [x] 1.600 J
- [ ] 2.100 J

Petunjuk: Daya 500 W berarti usaha 500 J setiap detik.
Pembahasan: $Q_c = 3,2 \times 500 = 1.600$ J. Yang 2.100 J adalah kalor yang dilepas ke luar.
:::

:::cek
Di luar 34 °C. Cara mana yang membuat AC memakai listrik paling sedikit untuk setiap joule kalor yang dipindahkan?

- [ ] Menurunkan suhu kamar dari 25 °C menjadi 18 °C
- [ ] Menutup unit luar dengan terpal
- [ ] Membuka jendela kamar
- [x] Menaikkan suhu kamar dari 18 °C menjadi 25 °C

Petunjuk: Lihat penyebut rumus COP terbesar.
Pembahasan: Menaikkan suhu kamar memperkecil $T_h - T_c$, jadi COP-nya naik. Menutup unit luar justru menghalangi kalornya lepas.
:::
