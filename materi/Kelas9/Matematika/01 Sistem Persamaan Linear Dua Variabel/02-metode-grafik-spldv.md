---
judul: Titik Temu Dua Garis
soal: 2
ringkas: Adik sudah jauh di depan saat kakak baru mengeluarkan sepeda. Di menit keberapa keduanya bertemu? Jawabannya bisa dilihat, bukan hanya dihitung.
pola: matematika
skrip: spldv
---
## Teka-teki | Bisakah kakak menyusul?

Adik berjalan kaki ke sekolah, 60 meter setiap menit. Enam menit kemudian kakak menyadari bekalnya tertinggal, lalu mengejar dengan sepeda, 180 meter setiap menit.

:::tebak menyusul
Kira-kira berapa menit kakak harus mengayuh sampai menyusul adik?
- * 3 menit
- 6 menit
- 9 menit
terbukti: Kakak mengayuh dari menit ke-6 sampai menit ke-9. Buktikan dengan alat di bawah.
meleset: Kakak hanya butuh 3 menit, dari menit ke-6 sampai menit ke-9. Lihat sendiri dengan alat di bawah.
:::

:::alat susul Geser waktunya
Jalan di atas dan grafik di bawah menunjukkan kejadian yang sama.
misi: jauh | Hentikan waktu tepat saat kakak berangkat
misi: temu | Temukan saat keduanya bertemu
:::

:::tanya
Apa arti titik tempat kedua garis itu berpotongan?
:::

## Cari polanya | Satu titik, dua syarat

Di titik potong, jarak adik **dan** jarak kakak sama. Titik itu memenuhi kedua persamaan sekaligus. Sekarang coba dengan dua garis lain.

:::alat titik Uji titiknya di dua persamaan
Seret titiknya, atau pakai tombol panah.
misi: satu | Cari titik yang memenuhi satu persamaan saja
misi: dua | Cari titik yang memenuhi keduanya
:::

## Kenapa begitu | Garis adalah kumpulan jawaban

Setiap titik di garis biru memenuhi persamaan pertama. Setiap titik di garis jingga memenuhi persamaan kedua. Yang memenuhi **keduanya** harus berada di kedua garis, dan itu hanya titik potongnya.

## Rumus dan syaratnya | Metode grafik

:::definisi Sistem persamaan linear dua variabel (SPLDV)
Dua persamaan linear dengan variabel yang sama dan harus benar bersamaan, misalnya
$$\begin{cases} x + 2y = 8 \\ x - y = -1 \end{cases}$$
Penyelesaiannya pasangan $(x, y)$ yang memenuhi keduanya. Di sini jawabannya $(2, 3)$.
:::

Menggambar satu garis cukup dengan dua titik. Yang paling mudah adalah titik potongnya dengan sumbu: isi $x = 0$, lalu isi $y = 0$.

:::svg gambar/dua-titik.svg
Untuk $x + y = 6$: kalau $x = 0$ maka $y = 6$, dan kalau $y = 0$ maka $x = 6$. Hubungkan kedua titiknya.
:::

## Contoh bertahap | Gambar, baca, periksa

:::bertahap
### Membaca titik potong
gambar: gambar/grafik-contoh.svg
Tentukan penyelesaian $x + y = 6$ dan $2x - y = 3$ dengan grafik.
1. Garis $x + y = 6$ lewat $(0, 6)$ dan $(6, 0)$.
2. Garis $2x - y = 3$ lewat $(0, -3)$ dan $(1,5; 0)$.
3. Dari gambar, kedua garis berpotongan di $(3, 3)$.
4. Periksa di kedua persamaan: $3 + 3 = 6$ dan $2 \times 3 - 3 = 3$. Benar, jadi penyelesaiannya $(3, 3)$.
### Mencari dua titik
Garis $3x + 4y = 24$ akan digambar. Di mana ia memotong kedua sumbu?
1. Di sumbu $y$, nilai $x =$ [[0]]
2. Maka $4y = 24$ dan $y =$ [[6]]
3. Di sumbu $x$, nilai $y = 0$. Maka $3x = 24$ dan $x =$ [[8]]
### Dua penyewaan sepeda
Penyewaan A memungut Rp10.000 di awal, lalu Rp4.000 per jam. Penyewaan B memungut Rp4.000 di awal, lalu Rp6.000 per jam. Setelah berapa jam biaya keduanya sama?
jawab: 3
satuan: jam
keliru: 22 | Itu biayanya dalam ribuan rupiah. Yang ditanyakan waktunya.
keliru: 6 | Itu selisih biaya awalnya, dalam ribuan rupiah. Setiap jam, selisih itu berkurang berapa?
bahas: Dalam ribuan rupiah, $y = 10 + 4x$ dan $y = 4 + 6x$. Di $x = 3$ keduanya bernilai 22, jadi garisnya berpotongan di $(3, 22)$. Sebelum 3 jam B lebih murah, sesudahnya A.
:::

## Jebakan umum | Grafik itu perkiraan

:::jebakan
### Membaca tanpa memeriksa
salah: Titik potongnya kelihatan di $(2, 1)$, selesai
benar: Masukkan $(2, 1)$ ke **kedua** persamaan
Titik potong bisa saja di $(2,1; 0,9)$. Di kertas, bedanya tidak terlihat.
### Hanya diperiksa di satu persamaan
salah: Persamaan pertama benar, jadi sudah pasti
benar: Kedua persamaan harus benar
Semua titik di garis pertama lolos di persamaan pertama, bukan hanya titik potongnya.
:::

Kalau jawabannya pecahan seperti $\left(\frac{7}{3}, \frac{5}{4}\right)$, grafik sulit dibaca. Untuk itu ada cara hitung di pelajaran-pelajaran berikutnya.

## Cek | Uji pemahamanmu

:::cek
Garis $x + 3y = 9$ memotong sumbu $y$ di titik …
- [ ] $(9, 0)$
- [ ] $(0, 9)$
- [x] $(0, 3)$
- [ ] $(3, 0)$
Petunjuk: Semua titik di sumbu $y$ punya $x = 0$.
Pembahasan: Isi $x = 0$: $3y = 9$, jadi $y = 3$. Titiknya $(0, 3)$.
:::

:::cek
Titik $(4, 1)$ ada di garis $x + y = 5$ dan juga di garis $x - 2y = 2$. Apa artinya?
- [x] $(4, 1)$ adalah penyelesaian sistem kedua persamaan itu
- [ ] Kedua garis itu sejajar
- [ ] $(4, 1)$ hanya penyelesaian persamaan pertama
- [ ] $(1, 4)$ juga penyelesaian sistem itu
Petunjuk: Di mana letak titik yang ada di kedua garis?
Pembahasan: Titik yang berada di kedua garis adalah titik potongnya, jadi memenuhi kedua persamaan. $(1, 4)$ gagal di persamaan kedua: $1 - 2 \times 4 = -7$.
:::

:::cek
Di grafik penyewaan sepeda tadi, garis A lebih landai daripada garis B. Apa artinya?
- [ ] Biaya awal A lebih murah
- [ ] A selalu lebih murah
- [ ] Sepeda A lebih lambat
- [x] Biaya A naik lebih sedikit setiap jam
Petunjuk: Sumbu mendatarnya jam, sumbu tegaknya biaya.
Pembahasan: Kemiringan menunjukkan kenaikan biaya per jam: Rp4.000 untuk A dan Rp6.000 untuk B. Biaya awalnya dibaca di sumbu tegak.
:::
