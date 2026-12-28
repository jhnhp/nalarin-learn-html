---
judul: Kuartil dan Persentil
soal: 10
ringkas: Median membagi data menjadi dua. Tiga batas membaginya menjadi empat, dan sembilan puluh sembilan batas menjadi seratus.
pola: matematika
sampul: gambar/antrean.webp
skrip: data
---

## Teka-teki | Antrean yang dibagi empat

![Delapan orang berbaris di depan loket](gambar/antrean.webp)

Delapan orang ini berbaris menurut lama antrenya, dari yang tercepat sampai yang terlama. Mereka akan dibagi menjadi empat kelompok yang sama banyak.

:::tanya
Di mana ketiga batasnya? Bagaimana kalau orangnya sembilan?
:::

## Cari polanya | Tambah satu orang

:::alat antre Letak ketiga batas
Ketiga batasnya disebut kuartil: $Q_1$, $Q_2$, dan $Q_3$. Waktunya angka contoh.
misi: antara | Cari banyak orang yang membuat ketiga batasnya jatuh di antara dua orang
misi: tepat | Cari banyak orang yang membuat ketiga batasnya tepat mengenai satu orang
:::

## Kenapa begitu | Bulat atau tidak bulat

Kalau $\frac{n}{4}$ bulat, seperempat datanya pas, jadi batasnya jatuh di antara dua data. Kalau tidak bulat, batasnya jatuh pada satu data, dan data itulah kuartilnya.

## Rumus dan syaratnya | Data tunggal dan data kelompok

:::rumus Kuartil data tunggal
Urutkan datanya, lalu hitung $\frac{i}{4} \times n$ untuk $Q_i$.

- Hasilnya bulat: ambil tengah antara data itu dan data berikutnya.
- Hasilnya tidak bulat: bulatkan ke atas, lalu ambil data itu.
:::

**Jangkauan antarkuartil** adalah $JAK = Q_3 - Q_1$, yaitu lebar separuh data yang di tengah.

:::rumus Persentil data kelompok
$$P_i = T_b + \frac{\frac{i}{100}n - F}{f} \times p$$

$P_{25} = Q_1$, $P_{50}$ adalah median, dan $P_{75} = Q_3$.
:::

:::info Kalau hasilnya berbeda
Ada beberapa aturan untuk mencari kuartil, jadi kalkulator atau aplikasi lain bisa memberi angka yang sedikit berbeda. Pelajaran ini memakai aturan di buku Kelas 10.
:::

## Contoh bertahap | Cari letaknya, lalu nilainya

:::bertahap
### Sembilan data
Datanya 3, 4, 6, 7, 8, 10, 11, 13, 16.
1. $\frac{9}{4} = 2,25$, dibulatkan ke atas menjadi 3. Data ke-3 adalah 6, jadi $Q_1 = 6$.
2. $\frac{3 \times 9}{4} = 6,75$, dibulatkan menjadi 7. Data ke-7 adalah 11, jadi $Q_3 = 11$.
3. $JAK = 11 - 6 = 5$
### Delapan data
Datanya 12, 15, 15, 18, 20, 22, 25, 30.
1. $\frac{8}{4} =$ [[2]], hasilnya bulat.
2. $Q_1$ di tengah data ke-2 dan ke-3, yaitu [[15]].
3. $Q_3$ di tengah data ke-6 dan ke-7, yaitu [[23,5]].
### Persentil data kelompok
Waktu tempuh 50 siswa: 1–10 ada 6, 11–20 ada 14, 21–30 ada 17, 31–40 ada 9, 41–50 ada 4. Berapa $P_{40}$?
jawab: 20,5
satuan: menit
keliru: 20 | 20 adalah letaknya, yaitu data ke-20. Yang dicari nilainya.
keliru: 40 | 40 adalah nomor persentilnya.
bahas: Letaknya $\frac{40}{100} \times 50 = 20$, di kelas 11–20. Nilainya $10,5 + \frac{20 - 6}{14} \times 10 = 20,5$.
:::

## Jebakan umum | Letak bukan nilai

:::jebakan
### Letak dikira nilai
salah: Ada 12 data, jadi $Q_1 = 3$
benar: $Q_1$ di tengah data ke-3 dan ke-4
### Lupa mengurutkan
salah: Data ke-3 diambil dari daftar yang masih acak
benar: Urutkan dari yang terkecil, baru cari data ke-3
:::

## Cek | Uji pemahamanmu

:::cek
Datanya 2, 3, 3, 5, 8, 9, 12. Nilai $Q_3$ adalah …

- [ ] 5,25
- [ ] 8
- [x] 9
- [ ] 12

Petunjuk: $\frac{3 \times 7}{4} = 5,25$.
Pembahasan: 5,25 dibulatkan ke atas menjadi 6. Data ke-6 adalah 9.
:::

:::cek
Datanya 6, 9, 10, 14, 15, 17, 20, 24, 25, 28, 30, 31. Jangkauan antarkuartilnya adalah …

- [x] 14,5
- [ ] 25
- [ ] 15
- [ ] 6

Petunjuk: $Q_1$ di tengah data ke-3 dan ke-4, $Q_3$ di tengah data ke-9 dan ke-10.
Pembahasan: $Q_1 = 12$ dan $Q_3 = 26,5$, jadi $JAK = 14,5$. Angka 25 adalah jangkauan seluruh data.
:::

:::cek
Nilai Rani berada di persentil ke-80. Artinya …

- [ ] nilai Rani 80
- [ ] Rani menjawab benar 80% soal
- [ ] sekitar 20% peserta nilainya di bawah Rani
- [x] sekitar 80% peserta nilainya di bawah Rani

Petunjuk: Persentil membandingkan dengan peserta lain.
Pembahasan: Persentil menunjukkan bagian data yang berada di bawah nilai itu, bukan nilainya sendiri.
:::
