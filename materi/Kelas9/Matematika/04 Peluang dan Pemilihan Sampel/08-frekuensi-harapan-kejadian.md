---
judul: Frekuensi Harapan
soal: 12, 20
ringkas: Stan bazar menunggu 160 pengunjung. Cukupkah 20 boneka untuk hadiahnya?
pola: matematika
sampul: gambar/stan-bazar.webp
skrip: sampel
---
## Teka-teki | Dua puluh boneka untuk sehari

![Stan bazar dengan roda putar delapan bagian yang satu bagiannya berbintang, dan rak berisi 20 boneka beruang](gambar/stan-bazar.webp)

Kedelapan bagian roda ini sama besar. Hari ini 160 pengunjung memutarnya, masing-masing satu kali. Yang berhenti di bintang mendapat boneka.

:::tebak stok
Panitia menyiapkan 20 boneka. Cukupkah?
- Pasti cukup
- * Mungkin cukup, mungkin kurang
- Pasti kurang
terbukti: $\frac{1}{8} \times 160 = 20$ hanya perkiraan. Kalau hari seperti ini diulang 100 kali, kira-kira 44 harinya punya lebih dari 20 pemenang.
meleset: $\frac{1}{8} \times 160 = 20$ hanya perkiraan, dan banyak pemenangnya naik turun. Kalau hari seperti ini diulang 100 kali, kira-kira 44 harinya punya lebih dari 20 pemenang.
:::

## Cari polanya | Seratus hari di stan yang sama

:::alat bazar Atur stoknya
Batang merah menandai hari yang bonekanya kurang.
misi: seratus | Jalankan 100 hari dengan stok sama dengan harapannya
misi: aman | Cari stok yang kurang paling banyak pada 5 dari 100 hari. Stoknya boleh sampai 10 boneka di atas harapannya
misi: tigapuluh | Ubah roda atau pengunjungnya supaya harapannya 30
:::

## Kenapa begitu | Satu dari setiap delapan

:::svg gambar/kelompok-delapan.svg
Dalam 160 putaran ada 20 kelompok berisi delapan. Rata-rata ada satu pemenang di setiap kelompok, jadi semuanya 20.
:::

## Rumus dan syaratnya | Peluang dikali banyak percobaan

:::rumus Frekuensi harapan
$$\text{frekuensi harapan } A = P(A) \times n$$
$n$ adalah banyak percobaan. Hasilnya perkiraan, jadi kenyataannya bisa lebih atau kurang.
:::

Kalau peluang teoretisnya tidak bisa dihitung, pakai peluang empiris.

## Contoh bertahap | Dadu, lampu, dan banyak percobaan

:::bertahap
### Mata kembar
Dua dadu dilempar 180 kali. Berapa frekuensi harapan muncul mata kembar?
1. Mata kembar ada 6 dari 36 hasil: $P(A) = \frac{6}{36} = \frac{1}{6}$.
2. Frekuensi harapannya $\frac{1}{6} \times 180 = 30$ kali.
### Lampu yang rusak
Dari 400 lampu yang diperiksa, 12 rusak. Kira-kira berapa lampu yang rusak dalam kiriman 5.000 lampu?
1. Peluang empirisnya $\frac{12}{400} = {}$ [[0,03]].
2. Perkiraannya $0,03 \times 5.000 = {}$ [[150]] lampu.
### Giliranmu
Peluang sebuah kejadian 0,45. Berapa kali percobaannya supaya frekuensi harapannya 90?
jawab: 200
satuan: kali
keliru: 40,5 | Itu $0,45 \times 90$. Yang dicari banyak percobaannya.
bahas: $0,45 \times n = 90$, jadi $n = 90 : 0,45 = 200$.
:::

## Jebakan umum | Harapan bukan janji

:::jebakan
### Dikira pasti terjadi
salah: Dadu dilempar 60 kali, jadi mata 2 pasti muncul 10 kali
benar: Dadu dilempar 60 kali, jadi mata 2 diperkirakan muncul sekitar 10 kali
Muncul 7 kali atau 13 kali pun masih wajar.
### Dikira peluang
salah: Frekuensi harapannya 10, jadi peluangnya 10
benar: Frekuensi harapannya 10 dari 60 lemparan, jadi peluangnya $\frac{10}{60} = \frac{1}{6}$
Peluang tidak pernah lebih dari 1.
:::

## Cek | Uji pemahamanmu

:::cek
Roda dengan 5 bagian sama besar, 2 di antaranya merah, diputar 70 kali. Frekuensi harapan berhenti di merah adalah …

- [ ] 14 kali
- [x] 28 kali
- [ ] 35 kali
- [ ] 42 kali

Petunjuk: Peluang berhenti di merah $\frac{2}{5}$.
Pembahasan: $\frac{2}{5} \times 70 = 28$ kali.
:::

:::cek
Koin yang seimbang dilempar 100 kali dan muncul 56 angka. Koin itu dilempar 100 kali lagi. Frekuensi harapan angka pada 100 lemparan yang baru adalah …

- [ ] 44 kali
- [ ] 56 kali
- [x] 50 kali
- [ ] 53 kali

Petunjuk: Apakah lemparan baru harus mengganti kelebihan yang lama?
Pembahasan: Lemparan baru tidak bergantung pada lemparan lama. Harapannya tetap $\frac{1}{2} \times 100 = 50$ kali.
:::

:::cek
Setiap pembeli jus boleh memutar roda. Peluang mendapat jus gratis $\frac{1}{10}$, dan harga satu jus Rp5.000. Untuk 200 pembeli, kira-kira nilai jus gratis yang perlu disiapkan adalah …

- [x] Rp100.000
- [ ] Rp50.000
- [ ] Rp20.000
- [ ] Rp1.000.000

Petunjuk: Hitung dulu banyak pembeli yang diharapkan mendapat jus gratis.
Pembahasan: Harapannya $\frac{1}{10} \times 200 = 20$ pembeli. Nilainya $20 \times 5.000 = 100.000$ rupiah.
:::
