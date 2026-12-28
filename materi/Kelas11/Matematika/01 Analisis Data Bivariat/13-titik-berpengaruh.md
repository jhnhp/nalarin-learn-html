---
judul: Satu Titik yang Menarik Garisnya
soal: 16 | 20 | 14
ringkas: Delapan warung tidak menunjukkan hubungan apa pun. Satu swalayan ikut dihitung, dan korelasinya tiba-tiba menjadi 0,87.
pola: matematika
sampul: gambar/warung-swalayan.webp
skrip: bivariat
---

## Teka-teki | Delapan warung dan satu swalayan

![Delapan warung kecil berjajar di tepi jalan, dan satu swalayan besar di ujungnya](gambar/warung-swalayan.webp)

Luas dan banyak pembeli delapan warung dicatat (contoh). Tidak ada hubungannya: $r \approx -0,01$.

:::tebak tambah-swalayan
Satu swalayan yang luas dan ramai ikut dihitung. Berapa $r$ sekarang?
- Tetap dekat 0, karena delapan lawan satu
- Sekitar 0,1
- * Sekitar 0,87
terbukti: Satu titik yang jauh bisa memunculkan korelasi kuat. Coba sendiri di alat berikutnya.
meleset: Sekitar 0,87. Satu titik yang jauh cukup untuk memunculkan korelasi kuat. Coba sendiri di alat berikutnya.
:::

## Cari polanya | Pindahkan titik P

:::alat pencilan Delapan warung dan titik P
misi: semu | Buat korelasi positif yang kuat hanya dengan memindahkan P
misi: balik | Buat garisnya berbalik turun
:::

## Kenapa begitu | Memegang ujung garisnya

Data yang jauh dari pola umumnya disebut **pencilan**. Kalau letaknya jauh ke samping, pengaruhnya paling besar: P seperti memegang ujung garis, sedangkan titik lain berkumpul di pangkalnya. Titik seperti ini disebut **titik berpengaruh** (*leverage*).

:::svg gambar/tiga-pencilan.svg
Garis putus-putus tanpa pencilan, garis hijau dengan pencilan.
:::

## Rumus dan syaratnya | Pencilannya dipakai atau tidak?

| Yang terjadi | Yang dilakukan |
|---|---|
| Garisnya tidak berubah | Boleh dipakai, boleh tidak |
| Garisnya berubah, tetapi korelasinya memang ada | Tetap dipakai |
| Korelasi baru muncul karena pencilan itu | Tidak dipakai untuk menyimpulkan korelasi |

:::awas Periksa dulu, jangan langsung dibuang
Pencilan bisa berupa salah catat, bisa juga kejadian yang memang langka. Cari sebabnya, lalu tulis hasilnya dengan dan tanpa titik itu.
:::

## Contoh bertahap | Empat titik, lalu satu lagi

:::bertahap
### Tanpa pencilan
Empat titik membentuk persegi: $(1, 2)$, $(1, 4)$, $(3, 2)$, $(3, 4)$. Berapa $r$?
1. Titik rata-ratanya $(2, 3)$, tepat di tengah persegi.
2. $SS_{xy} = 1 - 1 - 1 + 1 = 0$.
3. Jadi $r = 0$, dan garis best-fit-nya mendatar di $\hat{y} = 3$.
### Ditambah titik yang jauh
Titik kelima $(12, 13)$ ditambahkan. Titik rata-ratanya menjadi $(4, 5)$.
1. Titik kelima menyumbang $8 \times 8 =$ [[64]] ke $SS_{xy}$. Keempat titik lama menyumbang $9 + 3 + 3 + 1 = 16$.
2. Jadi $SS_{xy} =$ [[80]], sedangkan $SS_{xx} = 84$ dan $SS_{yy} = 84$.
3. $r = \frac{80}{84} \approx$ [[0,95]]. Satu titik mengubah $r$ dari 0 menjadi hampir 1.
### Jauh, tetapi setinggi rata-rata
Kalau titik kelimanya $(12, 3)$, titik rata-ratanya $(4, 3)$. Berapa $SS_{xy}$ sekarang?
jawab: 0
keliru: 80 | Itu untuk titik $(12, 13)$. Simpangan $y$ titik $(12, 3)$ berbeda.
keliru: 24 | Simpangannya dihitung dari titik rata-rata $(4, 3)$, jadi simpangan $y$-nya 0.
bahas: Titik kelima menyumbang $8 \times 0 = 0$. Keempat titik lama menyumbang $3 - 3 + 1 - 1 = 0$. Garisnya tetap mendatar.
:::

## Jebakan umum | Kalah banyak, tetapi berpengaruh

:::jebakan
### Satu titik dianggap tidak berarti
salah: Delapan titik lawan satu, jadi garisnya tidak berubah
benar: Yang menentukan letaknya, bukan banyaknya
### Hanya membaca r
salah: $r = 0,87$, jadi makin luas toko, makin banyak pembelinya
benar: Lihat diagram pencarnya. Tanpa swalayan, $r$ hampir nol
:::

## Cek | Uji pemahamanmu

:::cek
Titik mana yang paling kuat memutar garis best-fit, kalau data lainnya berkumpul di $x$ antara 1 dan 5?

- [x] titik di $x = 20$, jauh di atas titik lainnya
- [ ] titik di $x = 3$, sedikit di atas titik lainnya
- [ ] titik di $x = 5$, setinggi titik lainnya
- [ ] titik tepat di titik rata-rata

Petunjuk: Makin jauh ke samping, makin mudah garisnya diputar.
Pembahasan: Titik di $x = 20$ jauh ke samping dan jauh ke atas, jadi ia menarik ujung garisnya.
:::

:::cek
Sebuah pencilan terletak jauh di kanan, tetapi tepat di perpanjangan garis best-fit titik lainnya. Garisnya …

- [ ] berputar menjadi mendatar
- [ ] berbalik arah
- [x] hampir tidak berubah
- [ ] tidak bisa dihitung

Petunjuk: Ke mana titik itu menarik garisnya?
Pembahasan: Titiknya sudah berada di arah garis, jadi tidak ada tarikan ke atas atau ke bawah.
:::

:::cek
Sebuah data menunjukkan korelasi kuat hanya karena satu titik yang sangat jauh. Langkah pertama yang tepat adalah …

- [ ] menghapus titik itu tanpa mencatatnya
- [x] memeriksa apakah titik itu salah catat
- [ ] melaporkan korelasinya saja
- [ ] menambah titik lain di dekatnya

Petunjuk: Pencilan bisa kesalahan, bisa juga kejadian sungguhan.
Pembahasan: Cari dulu sebabnya. Setelah itu, tulis hasilnya dengan dan tanpa titik itu.
:::
