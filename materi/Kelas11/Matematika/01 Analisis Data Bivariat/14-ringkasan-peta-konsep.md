---
judul: Rangkuman dan Latihan Campuran
ringkas: Kenali jenis datanya, gambar dulu, baru hitung. Setelah itu, hati-hati menyimpulkan.
pola: rangkuman
---

## Peta konsep | Dari jenis data ke kesimpulan

:::alur Memilih caranya
Catat dua variabel dari orang atau benda yang sama
**Lihat jenis keduanya**
- Kategorikal dan kategorikal: tabel silang, lalu bandingkan persentasenya
- Kategorikal dan numerikal: box plot berdampingan
- Numerikal dan numerikal: diagram pencar, lalu korelasi dan garis best-fit
:::

:::alur Sebelum memakai garis best-fit
Lihat arah, bentuk, dan kekuatannya
**Cari pencilan**, lalu lihat pola residualnya
Periksa apakah $x$ di dalam jangkauan data
Jangan menyimpulkan sebab-akibat dari korelasi saja
:::

## Lembar rangkuman | Satu halaman untuk dicetak

:::rangkuman Rangkuman Analisis Data Bivariat
Semua yang perlu diingat dari bab ini dalam satu lembar.

### Dua jenis data
Kategorikal: label atau kelompok, termasuk nomor punggung. Numerikal: rata-ratanya punya arti.

### Tabel silang dan matriks
Ordonya $\text{banyak baris} \times \text{banyak kolom}$. Matriks dijumlahkan seletak kalau ordonya sama.

### Frekuensi relatif
Pembaginya semua data. Kalau **bersyarat**, pembaginya jumlah baris atau kolomnya.

### Asosiasi
Ada kalau persentase bersyaratnya berbeda jauh. Hampir sama: tidak ada.

### Kovarians
$$\text{Cov} = \frac{\sum (x - \bar{x})(y - \bar{y})}{n}$$
Yang dibaca hanya tandanya.

### Koefisien korelasi
$$r = \frac{SS_{xy}}{\sqrt{SS_{xx} \times SS_{yy}}}$$
Dari $-1$ sampai $1$. Jaraknya dari nol: sampai 0,3 lemah, sampai 0,7 sedang, lebih dari 0,7 kuat.

### Garis best-fit
$$\hat{y} = a + bx$$
$$b = \frac{SS_{xy}}{SS_{xx}}$$
$$a = \bar{y} - b\bar{x}$$
Selalu melewati $(\bar{x}, \bar{y})$.

### Residual
$$e = y - \hat{y}$$
Plot residual yang acak berarti garis lurusnya cocok.

### Koefisien determinasi
$r^2$ adalah bagian variasi $y$ yang dijelaskan oleh $x$. Sisanya $1 - r^2$.

### Interpolasi dan ekstrapolasi
Di dalam jangkauan data: interpolasi. Di luarnya: ekstrapolasi, kurang pasti.

### Pencilan
Satu titik jauh bisa memutar garis dan memunculkan korelasi semu.

### Sebab-akibat
Korelasi belum membuktikan sebab. Cari variabel tersembunyinya.
:::

## Jebakan umum | Cari yang pernah kamu lakukan

| Salah | Benar |
|---|---|
| Kode buku 813 termasuk data numerikal | Kategorikal, karena hanya label |
| Membandingkan banyak orang di kelompok yang tidak sama besar | Bandingkan persentasenya |
| $r = -0,9$ lebih lemah daripada $r = 0,3$ | Lihat jaraknya dari nol |
| $r = 0,5$ berarti 50% variasinya dijelaskan | $r^2 = 0,25$, jadi 25% |
| $e = \hat{y} - y$ | $e = y - \hat{y}$ |
| $r$ hampir 1, jadi ramalan sejauh apa pun tepat | Hanya di dalam jangkauan data |

## Latihan campuran | Caranya tidak diberi tahu

:::cek
Dari 54 pengunjung sore, 36 membeli karcis di loket. Dari 36 pengunjung pagi, 24 membeli karcis di loket. Kesimpulannya …

- [x] waktu datang dan cara membeli karcis tidak berasosiasi
- [ ] pengunjung sore lebih suka membeli di loket
- [ ] pengunjung pagi lebih suka membeli di loket
- [ ] tidak bisa dibandingkan, karena kelompoknya tidak sama besar

Petunjuk: Hitung persentase di setiap kelompok.
Pembahasan: Sore $\frac{36}{54}$ dan pagi $\frac{24}{36}$, keduanya $\frac23$ atau sekitar 66,7%. Persentasenya sama, jadi tidak ada asosiasi.
:::

:::cek
Tanpa menghitung simpangannya, koefisien korelasi $(1, 10)$, $(2, 8)$, $(3, 6)$, $(4, 4)$ adalah …

- [ ] $-2$
- [x] $-1$
- [ ] $0$
- [ ] $1$

Petunjuk: Setiap $x$ bertambah 1, $y$ berubah berapa?
Pembahasan: Setiap $x$ naik 1, $y$ turun tepat 2. Semua titik ada di satu garis lurus yang turun, jadi $r = -1$. Angka $-2$ adalah kemiringannya.
:::

:::cek
Garis best-fit $\hat{y} = 3 + 2x$ dibuat dari data $x$ antara 1 dan 10. Pernyataan yang benar adalah …

- [ ] koefisien korelasinya 2
- [ ] perkiraan untuk $x = 25$ termasuk interpolasi
- [ ] kalau di $x = 4$ datanya 12, residualnya $-1$
- [x] kalau $\bar{x} = 5$, maka $\bar{y} = 13$

Petunjuk: Titik mana yang pasti dilewati garis best-fit?
Pembahasan: Garisnya melewati $(\bar{x}, \bar{y})$, jadi $\bar{y} = 3 + 2 \times 5 = 13$. Di $x = 4$ perkiraannya 11, jadi residualnya $12 - 11 = 1$.
:::

:::kuis
Ada 3 paket, masing-masing 20 soal dengan pembahasan. Paket 1 tentang tabel silang, asosiasi, diagram pencar, korelasi, dan garis best-fit. Paket 2 dan 3 juga menanyakan kovarians, residual, dan koefisien determinasi.
:::
