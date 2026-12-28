---
judul: Varian dan Simpangan Baku
soal: 6, 13
ringkas: Dua kelompok bisa punya rata-rata yang sama tetapi sangat berbeda. Yang membedakan adalah seberapa jauh datanya menyebar.
pola: matematika
sampul: gambar/dua-sasaran.webp
skrip: data
---

## Teka-teki | Siapa yang lebih ajek?

![Dua sasaran panah: anak panah di kiri berkumpul rapat, di kanan menyebar sampai ke tepi](gambar/dua-sasaran.webp)

Lima tembakan pemanah kiri bernilai 7, 8, 8, 8, 9. Pemanah kanan mendapat 4, 7, 9, 10, 10. Rata-rata keduanya sama, yaitu 8.

:::tebak ajek
Siapa yang lebih bisa diandalkan untuk mendapat 8 lagi?
- * Pemanah kiri
- Pemanah kanan
- Sama saja, karena rata-ratanya sama
terbukti: Semua nilainya dekat dengan 8.
meleset: Pemanah kiri. Semua nilainya dekat dengan 8, sedangkan nilai pemanah kanan jauh naik turun.
:::

## Cari polanya | Persegi dari setiap selisih

:::alat simpangan Empat data dan rata-ratanya
Sisi setiap persegi adalah jarak data itu dari rata-ratanya. Varian adalah rata-rata luas perseginya.
misi: dua | Buat simpangan baku tepat 2
misi: nol | Buat simpangan baku nol
misi: lebar | Buat rata-rata 6 dengan simpangan baku lebih dari 4
:::

## Kenapa begitu | Kenapa dikuadratkan?

Selisih data dari rata-ratanya ada yang positif dan ada yang negatif, dan jumlahnya selalu nol. Kalau dikuadratkan, semuanya menjadi positif. Setelah dirata-ratakan, hasilnya diakarkan supaya satuannya kembali seperti semula.

## Rumus dan syaratnya | Tiga ukuran sebaran

:::rumus Varian dan simpangan baku
$$\sigma^2 = \frac{\sum (x - \bar{x})^2}{n}$$
$$\sigma = \sqrt{\sigma^2}$$
:::

| Ukuran | Yang dilihat |
|---|---|
| Jangkauan | Data terbesar dikurangi terkecil |
| Jangkauan antarkuartil | Lebar separuh data yang di tengah |
| Simpangan baku | Jarak khas semua data dari rata-rata |

:::info Dua tombol di kalkulator
Kalkulator ilmiah sering punya dua hasil. $\sigma$ membagi dengan $n$, seperti di buku ini. $s$ membagi dengan $n - 1$, dan dipakai kalau datanya hanya sampel.
:::

## Contoh bertahap | Dua pemanah

:::bertahap
### Pemanah kiri
Nilainya 7, 8, 8, 8, 9 dengan rata-rata 8.
1. Selisihnya $-1$, 0, 0, 0, dan 1.
2. Jumlah kuadratnya $1 + 0 + 0 + 0 + 1 = 2$.
3. $\sigma^2 = \frac{2}{5} = 0,4$ dan $\sigma \approx 0,63$
### Pemanah kanan
Nilainya 4, 7, 9, 10, 10 dengan rata-rata 8.
1. Jumlah kuadrat selisihnya $16 + 1 + 1 + 4 + 4 =$ [[26]].
2. Variannya [[5,2]].
3. Simpangan bakunya kira-kira [[2,3|2,28]], jauh lebih besar daripada pemanah kiri.
### Coba sendiri
Berapa varian dari 3, 5, 5, 7?
jawab: 2
keliru: 8 | 8 baru jumlah kuadrat selisihnya. Bagi dengan banyak data.
keliru: 1,41 | Itu simpangan bakunya. Yang ditanyakan variannya.
bahas: Rata-ratanya 5. Variannya $\frac{4 + 0 + 0 + 4}{4} = 2$.
:::

## Jebakan umum | Sebaran bukan tinggi rendahnya nilai

:::jebakan
### Berhenti di varian
salah: $\sigma^2 = 5,2$, jadi simpangan bakunya 5,2
benar: $\sigma = \sqrt{5,2} \approx 2,28$
### Simpangan baku besar dikira nilainya bagus
salah: Simpangan bakunya lebih besar, jadi nilainya lebih tinggi
benar: Nilainya lebih menyebar, bisa sangat tinggi atau sangat rendah
:::

## Cek | Uji pemahamanmu

:::cek
Jangkauan data 18, 25, 9, 31, 14 adalah …

- [ ] 4
- [x] 22
- [ ] 19,4
- [ ] 31

Petunjuk: Cari data terbesar dan terkecilnya dulu.
Pembahasan: $31 - 9 = 22$. Angka 4 muncul kalau yang dikurangkan data pertama dan terakhir.
:::

:::cek
Simpangan baku data 6, 6, 10, 10 adalah …

- [ ] 4
- [ ] 8
- [ ] 16
- [x] 2

Petunjuk: Rata-ratanya 8, jadi setiap data berjarak 2.
Pembahasan: Variannya $\frac{4 + 4 + 4 + 4}{4} = 4$, dan akarnya 2. Angka 4 adalah variannya.
:::

:::cek
Setiap data ditambah 5. Yang terjadi adalah …

- [x] rata-ratanya naik 5, simpangan bakunya tetap
- [ ] rata-rata dan simpangan bakunya naik 5
- [ ] rata-ratanya tetap, simpangan bakunya naik 5
- [ ] rata-rata dan simpangan bakunya tetap

Petunjuk: Bayangkan semua titik digeser bersama-sama.
Pembahasan: Semua data bergeser sama jauh, jadi jaraknya dari rata-rata yang baru tidak berubah.
:::
