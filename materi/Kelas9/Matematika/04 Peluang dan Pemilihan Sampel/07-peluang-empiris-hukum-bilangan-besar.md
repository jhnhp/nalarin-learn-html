---
judul: Peluang dari Percobaan
soal: 13
ringkas: Gelas kertas bisa mendarat tegak, terbalik, atau rebah. Apakah peluangnya masing-masing sepertiga?
pola: matematika
sampul: gambar/gelas-kertas.webp
skrip: sampel
lama: miskonsepsi-peluang
---
## Teka-teki | Gelas kertas yang dilempar

![Gelas kertas melayang di atas meja. Di meja ada gelas yang tegak, terbalik, dan rebah](gambar/gelas-kertas.webp)

Gelas ini bisa mendarat dalam tiga posisi.

:::tebak gelas
Peluang gelasnya mendarat tegak adalah …
- $\frac{1}{3}$, karena posisinya ada tiga
- $\frac{1}{2}$, karena pilihannya tegak atau tidak
- * belum bisa dihitung, harus dicoba dulu
terbukti: Ketiga posisinya tidak sama mungkin, jadi rumus $\frac{n(A)}{n(S)}$ tidak berlaku. Peluangnya ditaksir dari banyak lemparan.
meleset: Rumus $\frac{n(A)}{n(S)}$ hanya berlaku kalau semua hasilnya sama mungkin. Gelas kertas lebih sering rebah, jadi peluangnya ditaksir dari banyak lemparan.
:::

## Cari polanya | Sepuluh lemparan, lalu ribuan

:::alat lempar Lempar dan catat
Kemungkinan gelas di alat ini hanya angka contoh.
misi: gelas | Lempar gelasnya sampai 200 kali
misi: meleset | Lempar koin tepat 10 kali sampai hasilnya bukan 5 banding 5
misi: dekat | Lempar koin lebih dari 2.000 kali. Ke mana garisnya menuju?
:::

## Kenapa begitu | Satu lemparan makin kecil pengaruhnya

Dari 1 angka dalam 2 lemparan menjadi 2 dalam 3, nilainya melompat dari 0,5 ke 0,67. Setelah 1.000 lemparan, satu lemparan lagi hanya menggesernya kurang dari 0,001.

:::cerita
### Abad ke-18 · Prancis
gambar: gambar/cerita-anak-koin.webp Ilustrasi seorang anak melempar koin sementara seorang ilmuwan mencatat hasilnya
Buffon menyuruh seorang anak melempar koin 4.040 kali. Kepala muncul 2.048 kali, frekuensi relatifnya 0,507.
### 1940 · Kamp tahanan di Denmark
gambar: gambar/cerita-kamp.webp Ilustrasi dua tahanan di barak, yang satu melempar koin dan yang lain mencatat
Untuk mengisi waktu selama ditahan, Kerrich melempar koin 10.000 kali. Kepala muncul 5.067 kali: 0,507.
### 2023 · Universitas Amsterdam
gambar: gambar/cerita-penelitian.webp Ilustrasi beberapa peneliti melempar koin dan merekam hasilnya
Sebanyak 48 orang melempar koin 350.757 kali. Kepala muncul 175.421 kali: 0,500.
### Sumber
Sumber: [catatan Buffon](https://gtfp.cs.rhul.ac.uk/pulskamp/Buffon/buffon.html), [Kerrich di Wikipedia](https://en.wikipedia.org/wiki/John_Edmund_Kerrich), dan [penelitian 2023](https://arxiv.org/html/2310.04153v4). Banyak lemparan Buffon dijumlahkan dari tabelnya. Gelas yang lebih sering rebah: [catatan percobaan](https://blogs.acu.edu/cornerstonef13/2013/09/06/cup-drop-results).
:::

## Rumus dan syaratnya | Dihitung dari catatan

:::rumus Frekuensi relatif
$$\text{frekuensi relatif } A = \frac{\text{banyak } A \text{ terjadi}}{\text{banyak percobaan}}$$
Nama lainnya **peluang empiris**. Makin banyak percobaannya, nilainya makin mendekati peluang teoretis. Sifat ini disebut **hukum bilangan besar**.
:::

## Contoh bertahap | Tutup botol, dadu, dan koin

:::bertahap
### Tutup botol
Tutup botol dilempar 250 kali dan mendarat terbuka ke atas 110 kali. Taksir peluangnya.
1. Frekuensi relatifnya $\frac{110}{250} = 0,44$.
2. Kedua sisi tutup botol berbeda bentuk, jadi 0,44 dipakai sebagai taksiran peluangnya.
### Dibandingkan dengan teorinya
Sebuah dadu dilempar 150 kali dan mata 5 muncul 30 kali. Berapa selisih peluang empiris dan peluang teoretisnya?
1. Peluang empirisnya $\frac{30}{150} = {}$ [[0,2]].
2. Peluang teoretisnya $\frac{1}{6} \approx 0,167$.
3. Selisihnya kira-kira [[0,033]].
### Giliranmu
Setelah 20 lemparan koin, frekuensi relatif angka 0,6. Lima lemparan berikutnya gambar semua. Berapa frekuensi relatif angka sekarang?
jawab: 0,48
keliru: 0,6 | Banyak lemparannya bertambah menjadi 25.
keliru: 12 | Itu banyak angka yang muncul. Bagi dengan 25.
bahas: Angka muncul $0,6 \times 20 = 12$ kali. Setelah 25 lemparan, nilainya $\frac{12}{25} = 0,48$.
:::

## Jebakan umum | Koin tidak punya ingatan

:::jebakan
### Menunggu giliran
salah: Sudah lima kali angka, jadi berikutnya giliran gambar
benar: Peluang gambar pada lemparan berikutnya tetap $\frac{1}{2}$
Koin tidak mengingat hasil sebelumnya.
### Percobaan sedikit langsung dipercaya
salah: 7 angka dari 10 lemparan, jadi koinnya pasti tidak seimbang
benar: 10 lemparan belum cukup untuk menyimpulkan
Koin yang seimbang pun memberi 7 angka atau lebih pada kira-kira 17 dari 100 percobaan seperti ini.
:::

## Cek | Uji pemahamanmu

:::cek
Tiga kelompok melempar tutup botol yang sama. Tutupnya terbuka ke atas 8 kali dari 10, 52 kali dari 100, dan 455 kali dari 1.000 lemparan. Taksiran peluang yang paling bisa dipercaya adalah …

- [ ] 0,8
- [ ] 0,52
- [x] 0,455
- [ ] 0,59, rata-rata ketiganya

Petunjuk: Perhatikan banyak lemparannya.
Pembahasan: Makin banyak lemparannya, makin kecil pengaruh kebetulan. Taksiran dari 1.000 lemparan adalah $\frac{455}{1.000} = 0,455$.
:::

:::cek
Setelah 80 percobaan, frekuensi relatif sebuah kejadian 0,35. Kejadian itu sudah terjadi …

- [x] 28 kali
- [ ] 35 kali
- [ ] 45 kali
- [ ] 52 kali

Petunjuk: Frekuensi relatif adalah bagian dari semua percobaan.
Pembahasan: $0,35 \times 80 = 28$ kali.
:::

:::cek
Dadu yang seimbang dilempar empat kali dan selalu keluar mata 6. Peluang keluar mata 6 pada lemparan kelima …

- [ ] 0
- [ ] kurang dari $\frac{1}{6}$
- [ ] lebih dari $\frac{1}{6}$
- [x] tetap $\frac{1}{6}$

Petunjuk: Apakah dadu mengingat empat lemparan sebelumnya?
Pembahasan: Hasil setiap lemparan tidak bergantung pada lemparan sebelumnya, jadi peluangnya tetap $\frac{1}{6}$.
:::
