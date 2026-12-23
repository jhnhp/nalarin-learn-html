---
judul: Diagram Kotak Garis
soal: 12, 13
ringkas: Lima angka cukup untuk menggambar sebaran data. Kotaknya memuat separuh data yang di tengah.
pola: matematika
sampul: gambar/model-kotak.webp
---
## Teka-teki | Bagian mana yang paling banyak isinya?

![Model kayu diagram kotak garis di atas penggaris 0 sampai 20: batang, dua tiang, kotak biru, dan satu garis jingga](gambar/model-kotak.webp)

Model kayu ini menyimpan data satu kelas dalam lima angka saja.

:::svg gambar/bagian-kotak.svg
Model yang sama dalam bentuk gambar. Panjang keempat bagiannya berbeda.
:::

:::tebak isi
Bagian dari 14 sampai 20 lebih panjang daripada bagian dari 6 sampai 9. Mana yang datanya lebih banyak?
- Bagian 14 sampai 20
- Bagian 6 sampai 9
- * Sama banyak
terbukti: Setiap bagian memuat sekitar seperempat data. Bagian yang panjang hanya lebih renggang.
meleset: Setiap bagian memuat sekitar seperempat data. Panjangnya menunjukkan kerenggangan, bukan banyaknya.
:::

## Cari polanya | Ganti datanya

:::sim sim/kuartil.html 640 Dari data ke diagram
Ubah angkanya dan lihat kotaknya bergerak. Ganti 18 menjadi 40. Bagian mana yang berubah?
:::

## Kenapa begitu | Garis ikut memanjang, kotak bertahan

Mengganti 18 menjadi 40 hanya memindahkan ujung garisnya. Kotaknya tetap, karena $Q_1$ dan $Q_3$ bergantung pada urutan di tengah. Jadi kotak menunjukkan sebaran tanpa terganggu pencilan.

## Rumus dan syaratnya | Lima angka yang dibutuhkan

:::definisi Ringkasan lima angka
Data terkecil, $Q_1$, median, $Q_3$, dan data terbesar.
:::

| Bagian gambar | Artinya |
|---|---|
| Ujung kiri dan kanan garis | Data terkecil dan terbesar |
| Sisi kotak | $Q_1$ dan $Q_3$ |
| Garis di dalam kotak | Median |
| Lebar kotak | Jangkauan antarkuartil |

Mean dan banyak data tidak terlihat di diagram ini.

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Dari data ke lima angka
Data: 5, 9, 4, 12, 7, 10, 16, 8.
1. Urutkan: 4, 5, 7, 8, 9, 10, 12, 16.
2. Median: $(8 + 9) : 2 = 8,5$.
3. $Q_1 = (5 + 7) : 2 = 6$ dan $Q_3 = (10 + 12) : 2 = 11$.
4. Kelima angkanya 4, 6, 8,5, 11, dan 16. Gambar kotak dari 6 sampai 11, garis median di 8,5, lalu tarik garis ke 4 dan 16.
### Membaca gambar di atas
Lihat lagi diagram di bagian teka-teki.
1. Jangkauannya $20 - 2 =$ [[18]]
2. Jangkauan antarkuartilnya $14 - 6 =$ [[8]]
3. Data yang lebih dari 14 kira-kira [[25]] persen.
### Giliranmu
Diagram kotak garis nilai 48 siswa mempunyai $Q_1 = 60$. Kira-kira berapa siswa yang nilainya di atas 60?
jawab: 36
satuan: siswa
keliru: 12 | Itu banyak siswa di bawah $Q_1$.
keliru: 24 | Itu banyak siswa di atas median.
bahas: Di atas $Q_1$ ada tiga dari empat bagian. $\frac34 \times 48 = 36$ siswa.
:::

## Jebakan umum | Panjang bukan banyak

:::jebakan
### Kotak yang lebar dianggap berisi lebih banyak
salah: Kotak kelas X lebih lebar, jadi siswanya lebih banyak
benar: Kotak kelas X lebih lebar, jadi nilai di tengahnya lebih menyebar
### Garis di kotak dianggap mean
salah: Garis di dalam kotak menunjukkan rata-rata
benar: Garis di dalam kotak menunjukkan median
Median tidak harus berada di tengah-tengah kotak.
:::

## Cek | Uji pemahamanmu

:::cek
Pada sebuah diagram kotak garis, jarak median ke $Q_3$ jauh lebih lebar daripada jarak $Q_1$ ke median. Artinya …

- [ ] lebih banyak data di antara median dan $Q_3$
- [ ] ada kesalahan, karena keduanya harus sama lebar
- [x] data di antara median dan $Q_3$ lebih renggang
- [ ] mean sama dengan median

Petunjuk: Berapa persen data di setiap bagian?
Pembahasan: Kedua bagian memuat data sama banyak, kira-kira 25%. Bagian yang lebih lebar berarti datanya lebih renggang.
:::

:::cek
Ringkasan lima angka suatu data: 10, 15, 22, 28, 40. Pernyataan yang benar adalah …

- [x] Separuh data yang di tengah berada di antara 15 dan 28
- [ ] Jangkauan antarkuartilnya 30
- [ ] Mean datanya 22
- [ ] Seperempat data lebih dari 22

Petunjuk: Urutannya terkecil, $Q_1$, median, $Q_3$, terbesar.
Pembahasan: $Q_1 = 15$ dan $Q_3 = 28$ membatasi separuh data di tengah. Angka 30 adalah jangkauannya, sedangkan 22 adalah median.
:::

:::cek
Diagram kotak garis dibuat dari tinggi 60 siswa. Kira-kira berapa siswa yang tingginya di antara $Q_1$ dan $Q_3$?

- [ ] 15
- [ ] 20
- [ ] 45
- [x] 30

Petunjuk: Di antara $Q_1$ dan $Q_3$ ada dua bagian.
Pembahasan: Dua dari empat bagian adalah 50%, jadi $\frac12 \times 60 = 30$ siswa.
:::
