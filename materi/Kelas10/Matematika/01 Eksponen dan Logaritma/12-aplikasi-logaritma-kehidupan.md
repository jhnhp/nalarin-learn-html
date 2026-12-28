---
judul: Mencari Waktunya
soal: 16, 20
ringkas: Kapan tabunganmu menjadi dua kali lipat? Waktunya ada di pangkat, dan logaritma mengambilnya dari sana.
pola: matematika
sampul: gambar/tabungan-tumbuh.webp
skrip: pangkat
---

## Teka-teki | Kapan sampai?

![Lima tumpukan koin yang makin tinggi dengan tunas di atasnya, di sebelah celengan](gambar/tabungan-tumbuh.webp)

Tabungan dengan bunga 5% per tahun dikali 1,05 setiap tahun. Setelah 2 tahun baru menjadi 1,1025 kali semula.

:::tanya
Setelah berapa tahun tabungannya menjadi dua kali lipat?
:::

Persamaannya $1,05^t = 2$. Basisnya tidak bisa disamakan seperti di pelajaran 8.

## Cari polanya | Tempat garisnya bertemu

:::alat tabung Kejar tujuannya
Garis putus-putus adalah tujuannya.
misi: tiga | Dengan bunga 6%, cari waktu sampai tiga kali lipat
misi: cepat | Cari bunga yang membuat tabungan dua kali lipat dalam kurang dari 6 tahun
:::

## Kenapa begitu | Turunkan t dari pangkat

Ambil $\log$ di kedua ruas:

$$\log 1,05^t = \log 2 \quad \text{jadi} \quad t \times \log 1,05 = \log 2$$

Sekarang $t$ sudah di bawah, dan tinggal dibagi: $t \approx \frac{0,301}{0,0212} \approx 14,2$ tahun.

## Rumus dan syaratnya | Waktu untuk berlipat

:::rumus Mencari waktu
$$a^t = k \quad \text{maka} \quad t = \frac{\log k}{\log a}$$

$a$ adalah pengali setiap periode, dan $k$ adalah berapa kali lipat tujuannya.
:::

## Contoh bertahap | Kali lipat dulu, lalu log

:::bertahap
### Yang tumbuh
Kabar menyebar tiga kali lipat setiap hari. Berapa hari sampai 200 kali semula? ($\log 2 \approx 0,301$ dan $\log 3 \approx 0,477$)
1. Persamaannya $3^t = 200$.
2. $\log 200 = \log 2 + \log 100 \approx 2,301$.
3. $t \approx \frac{2,301}{0,477} \approx 4,8$ hari.
### Yang tumbuh dengan persen
Penduduk bertambah 7% per tahun. Kapan menjadi dua kali lipat? ($\log 1,07 \approx 0,0294$)
1. Pengalinya [[1,07]].
2. $t \approx \frac{0,301}{0,0294}$, kira-kira [[10,2]] tahun.
### Yang meluruh
Zat tersisa 80% setiap jam. Berapa jam sampai tersisa seperlimanya? ($\log 0,2 \approx -0,699$ dan $\log 0,8 \approx -0,097$)
jawab: 7,2
satuan: jam
keliru: 4 | Itu $0,8 : 0,2$. Yang dibagi logaritmanya.
keliru: 0,14 | Terbalik. $\log 0,2$ di atas.
bahas: $0,8^t = 0,2$, jadi $t \approx \frac{-0,699}{-0,097} \approx 7,2$ jam. Minusnya saling menghapus.
:::

### Skala untuk angka yang jauh berbeda

![Seismograf mencatat getaran gempa sebagai garis merah di kertas gulung](gambar/seismograf.webp)

Getaran gempa besar bisa jutaan kali gempa kecil. Supaya mudah ditulis, yang dicatat hanya pangkatnya. Naik satu angka berarti sepuluh kali lipat.

:::alat skala Naik satu angka, sepuluh kali lipat
Atur dua nilai, lalu bandingkan.
misi: ph | Temukan dua pH yang keasamannya berbeda 1.000 kali
misi: gempa | Bandingkan getaran gempa bermagnitudo 5 dan 7
misi: bunyi | Bandingkan bunyi 60 dB dan 90 dB
:::

![Lima gelas dari cairan asam sampai basa dengan kertas pH di depannya](gambar/gelas-ph.webp "Ilustrasi. Angka di kertas adalah pH-nya.")

Sumber: USGS tentang [pH](https://www.usgs.gov/water-science-school/science/ph-and-water) dan [magnitudo gempa](https://www.usgs.gov/programs/earthquake-hazards/earthquake-magnitude-energy-release-and-shaking-intensity), serta NIDCD tentang [desibel](https://www.nidcd.nih.gov/health/how-sound-measured).

:::info Catatan buku
Di halaman 32, satu baris menulis $(1 + 0,5)^t$ untuk bunga 5%. Yang benar $(1 + 0,05)^t$, seperti di baris lainnya.
:::

## Jebakan umum | Kali lipat dan selisih

:::jebakan
### Memakai rupiah sebagai numerus
salah: $t = \frac{\log 6.000.000}{\log 1,05}$ untuk uang Rp3.000.000 yang menjadi Rp6.000.000
benar: $t = \frac{\log 2}{\log 1,05}$, karena uangnya menjadi 2 kali lipat
### Selisih skala dibaca biasa
salah: Magnitudo 8 bergetar dua kali magnitudo 4
benar: Bedanya 4 angka, jadi getarannya 10.000 kali
:::

## Cek | Uji pemahamanmu

:::cek
Sel berlipat dua setiap jam. Waktu sampai 30 kali semula kira-kira … ($\log 3 \approx 0,477$ dan $\log 2 \approx 0,301$)

- [ ] 15 jam
- [x] 4,9 jam
- [ ] 1,5 jam
- [ ] 5,9 jam

Petunjuk: $\log 30 = \log 3 + \log 10$.
Pembahasan: $\frac{1,477}{0,301} \approx 4,9$ jam. Periksa: $2^5 = 32$, sedikit di atas 30.
:::

:::cek
Air hujan pH 5 dibandingkan air murni pH 7 …

- [ ] 2 kali lebih asam
- [ ] 20 kali lebih asam
- [ ] 100 kali lebih basa
- [x] 100 kali lebih asam

Petunjuk: Selisihnya dua angka, dan pH kecil berarti asam.
Pembahasan: $10^2 = 100$ kali lebih asam.
:::

:::cek
Harga naik 4% per tahun ($\log 1,04 \approx 0,017$). Harganya menjadi tiga kali lipat ($\log 3 \approx 0,477$) setelah kira-kira …

- [ ] 12 tahun
- [ ] 50 tahun
- [x] 28 tahun
- [ ] 75 tahun

Petunjuk: Bagi $\log 3$ dengan $\log 1,04$.
Pembahasan: $\frac{0,477}{0,017} \approx 28$ tahun.
:::
