---
judul: Residual
soal: | 6, 12, 16 | 11, 19
ringkas: Empat kelompok data ini punya garis dan korelasi yang sama. Yang membongkar perbedaannya adalah sisa di antara titik dan garis.
pola: matematika
sampul: gambar/papan-tongkat.webp
skrip: bivariat
---

## Teka-teki | Seberapa jauh melesetnya?

![Papan kayu dengan bola-bola biru, satu batang hijau yang miring, dan tongkat jingga dari setiap bola ke batangnya](gambar/papan-tongkat.webp)

Bola biru adalah data, batang hijau adalah garis best-fit, dan tongkat jingga menunjukkan melesetnya.

:::tanya
Garisnya sudah yang terbaik. Lalu untuk apa sisanya dilihat lagi?
:::

## Cari polanya | Empat data, satu persamaan

Data ini disusun Francis Anscombe pada [tahun 1973](https://en.wikipedia.org/wiki/Anscombe%27s_quartet). Bandingkan persamaannya dulu, lalu buka plot residualnya.

:::alat kuartet Cocokkah garis lurusnya?
misi: acak | Temukan plot residual yang tidak berpola
misi: lengkung | Temukan plot residual yang melengkung
misi: sendiri | Temukan data yang garisnya ditentukan satu titik saja
:::

## Kenapa begitu | Sisa yang seharusnya acak

**Residual** adalah selisih data dengan perkiraannya. Positif kalau titiknya di atas garis, negatif kalau di bawah.

Di plot residual, garisnya dibuat mendatar di nol. Kalau garis lurusnya cocok, yang tersisa hanya naik turun yang acak. Kalau masih ada pola, garisnya melewatkan sesuatu.

:::svg gambar/pola-residual.svg
Hanya yang pertama cocok dengan garis lurus.
:::

## Rumus dan syaratnya | Data dikurangi perkiraan

:::rumus Residual
$$e = y - \hat{y}$$
Untuk garis best-fit, jumlah semua residualnya nol:
$$\sum e = 0$$
:::

## Contoh bertahap | Di atas atau di bawah garis?

:::bertahap
### Pemain yang berlatih 2 jam
Garis best-fit lima pemain basket $\hat{y} = 1,4 + 1,2x$. Pemain yang berlatih 2 jam memasukkan 5 lemparan. Berapa residualnya?
1. Perkiraannya $\hat{y} = 1,4 + 1,2 \times 2 = 3,8$.
2. Residualnya $e = 5 - 3,8 = 1,2$.
3. Positif, jadi titiknya di **atas** garis: ia memasukkan lebih banyak daripada perkiraan.
### Kain setelah 3 jam
Garis best-fit berat kain $\hat{y} = 8,6 - 1,3x$. Setelah 3 jam, beratnya 4 ons.
1. Perkiraannya $\hat{y} = 8,6 - 1,3 \times 3 =$ [[4,7]] ons.
2. Residualnya $e = 4 - 4,7 =$ [[-0,7]].
3. Titiknya berada di [[bawah|di bawah]] garis.
### Residual kelima
Empat residual pertama sebuah garis best-fit adalah $0,4$, $-1,1$, $0,9$, dan $-0,6$. Titik kelima perkiraannya 12. Berapa data sebenarnya?
jawab: 12,4
keliru: 11,6 | Jumlah keempat residualnya $-0,4$. Residual kelima harus membuat jumlahnya nol.
keliru: 0,4 | 0,4 adalah residual kelima. Tambahkan ke perkiraannya.
bahas: Jumlah keempatnya $-0,4$, jadi residual kelima $0,4$. Karena $e = y - \hat{y}$, datanya $y = 12 + 0,4 = 12,4$.
:::

## Jebakan umum | Urutan dan jumlahnya

:::jebakan
### Urutan pengurangan terbalik
salah: $e = \hat{y} - y$
benar: $e = y - \hat{y}$, data dikurangi perkiraan
### Jumlah nol dikira tanda cocok
salah: Jumlah residualnya nol, jadi garis lurusnya cocok
benar: Jumlahnya selalu nol untuk garis best-fit. Yang perlu dilihat polanya
:::

## Cek | Uji pemahamanmu

:::cek
Residual sebuah titik adalah $-3$. Artinya titik itu …

- [ ] tepat di garis best-fit
- [ ] 3 satuan di atas garis
- [ ] salah dicatat
- [x] 3 satuan di bawah garis

Petunjuk: $e = y - \hat{y}$ bernilai negatif. Mana yang lebih kecil?
Pembahasan: Datanya 3 lebih kecil daripada perkiraannya, jadi titiknya di bawah garis.
:::

:::cek
Garis best-fit sebuah data $\hat{y} = 40 - 1,5x$. Di $x = 12$, datanya $y = 25$. Residualnya …

- [ ] $-3$
- [x] $3$
- [ ] $22$
- [ ] $-15$

Petunjuk: Hitung perkiraannya dulu.
Pembahasan: $\hat{y} = 40 - 1,5 \times 12 = 22$, jadi $e = 25 - 22 = 3$.
:::

:::cek
Sebuah plot residual membentuk huruf U: positif di kiri, negatif di tengah, lalu positif di kanan. Artinya …

- [x] garis lurus kurang cocok, karena datanya melengkung
- [ ] garis lurus cocok, karena ada residual positif dan negatif
- [ ] korelasinya nol
- [ ] ada satu data yang salah catat

Petunjuk: Apakah residualnya naik turun secara acak?
Pembahasan: Residualnya masih berpola, jadi garis lurus melewatkan bentuk lengkung datanya.
:::
