---
judul: Jangkauan
soal: 4
ringkas: Dua kelompok bisa punya rata-rata yang sama, tetapi datanya sangat berbeda. Yang membedakan adalah sebarannya.
pola: matematika
skrip: data
---
## Teka-teki | Siapa yang lebih ajek?

:::svg gambar/dua-pemanah.svg
latar: gambar/sasaran.webp
Dua pemanah, masing-masing lima anak panah. Letaknya rekaan.
:::

:::tebak ajek
Pemanah mana yang hasilnya lebih ajek, atau hampir sama setiap kali?
- * Pemanah A
- Pemanah B
terbukti: Kelima anak panahnya berdekatan. Dalam data, ini disebut sebaran yang kecil.
meleset: Anak panah B berjauhan. Yang hasilnya hampir sama setiap kali adalah A.
:::

## Cari polanya | Lebarkan tanpa menggeser rata-ratanya

:::alat rentang Dua kelompok nilai
Atur sebaran kelompok B. Mean kedua kelompok selalu 50.
misi: sama | Buat jangkauan B sama dengan jangkauan A
misi: nol | Buat jangkauan B nol
misi: lebar | Buat jangkauan B sebesar 80
:::

## Kenapa begitu | Pusat dan sebaran menjawab hal berbeda

Mean memberi tahu di mana pusat datanya. Jangkauan memberi tahu seberapa jauh datanya terbentang. Data dengan jangkauan nol berarti semua nilainya sama.

## Rumus dan syaratnya | Terbesar dikurangi terkecil

:::rumus Jangkauan
$$R = \text{data terbesar} - \text{data terkecil}$$
:::

Jangkauan cepat dihitung, tetapi hanya memakai dua data. Satu pencilan saja sudah membuatnya besar.

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Suhu siang
Suhu lima kota (°C): 24, 31, 27, 33, 25. Berapa jangkauannya?
1. Terbesar 33, terkecil 24.
2. $R = 33 - 24 = 9$, jadi jangkauannya 9 °C.
### Ada bilangan negatif
Suhu lima malam di puncak gunung (°C): $-3$, 5, 2, $-8$, 1. Berapa jangkauannya?
1. Terbesar: [[5]]
2. Terkecil: [[-8]]
3. $R = 5 - (-8) =$ [[13]] °C
### Giliranmu
Data 12, 7, 15, dan $x$ mempunyai jangkauan 11. Kalau $x$ data terbesar, berapa nilainya?
jawab: 18
keliru: 26 | Jangkauan dihitung dari data terkecil, yaitu 7.
keliru: 23 | Data terkecilnya 7, bukan 12.
bahas: $x - 7 = 11$, jadi $x = 18$.
:::

## Jebakan umum | Bukan ujung ke ujung tulisan

:::jebakan
### Memakai data pertama dan terakhir
salah: Jangkauan 6, 15, 2, 9 dihitung dari $9 - 6$
benar: Jangkauan 6, 15, 2, 9 dihitung dari $15 - 2$
Cari yang terbesar dan terkecil, bukan yang ditulis di ujung.
### Sebaran kecil berarti nilainya bagus
salah: Jangkauan nilai kelas ini 3, jadi kelas ini pintar
benar: Jangkauan nilai kelas ini 3, jadi nilainya hampir sama
Nilai 20, 21, 22, 23 juga jangkauannya 3.
:::

## Cek | Uji pemahamanmu

:::cek
Data 6, 14, 9, 11 ditambah satu data lagi, yaitu 10. Jangkauannya …

- [x] tetap 8
- [ ] naik menjadi 10
- [ ] turun menjadi 4
- [ ] naik menjadi 18

Petunjuk: Apakah 10 lebih besar dari yang terbesar atau lebih kecil dari yang terkecil?
Pembahasan: Terbesar tetap 14 dan terkecil tetap 6, jadi jangkauannya $14 - 6 = 8$.
:::

:::cek
Dua mesin mengisi kantong tepung 500 gram. Hasil mesin K: 498, 503, 500, 499, 500. Hasil mesin L: 470, 530, 500, 490, 510. Mesin mana yang lebih ajek?

- [ ] Keduanya sama, karena mean-nya sama
- [ ] L, karena jangkauannya lebih besar
- [x] K, karena jangkauannya 5 gram, sedangkan L 60 gram
- [ ] K, karena mean-nya lebih besar

Petunjuk: Hitung mean dan jangkauan setiap mesin.
Pembahasan: Mean keduanya 500 gram. Jangkauan K $503 - 498 = 5$ dan L $530 - 470 = 60$. Isi kantong dari K hampir selalu sama.
:::
