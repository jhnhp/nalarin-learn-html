---
judul: Akar dan Pangkat Pecahan
soal: 8
ringkas: Kalau luas lantainya 9, sisinya 3. Kalau luasnya 13? Kamu bisa makin dekat, tetapi angkanya tidak pernah selesai.
pola: matematika
sampul: gambar/buka-lantai.webp
skrip: berpangkat
---
## Teka-teki | Berapa sisi lantai seluas 13 m²?

![Tiga lantai persegi seluas 9, 13, dan 16 meter persegi. Lantai yang tengah tidak berpetak](gambar/buka-lantai.webp)

Lantai seluas 9 m² berbentuk persegi sisinya 3 m, karena $3 \times 3 = 9$. Lantai seluas 16 m² sisinya 4 m.

:::tanya
Kalau luasnya 13 m², adakah angka desimal yang tepat untuk sisinya?
:::

## Cari polanya | Kejar luas 13

:::alat sisi Ubah sisinya sampai luasnya pas
Pakai penggesernya dulu, lalu tombol 0,01 untuk mengejar sedikit demi sedikit.
misi: bulat | Buat persegi seluas tepat 25 m²
misi: tiga | Temukan sisi yang luasnya paling dekat dengan 13 m²
:::

$3,60$ terlalu pendek, $3,61$ terlalu panjang. Ditambah angka di belakang koma pun, hasilnya tidak pernah tepat 13.

## Kenapa begitu | Kebalikan dari menguadratkan

:::svg gambar/sisi-persegi.svg
latar: gambar/sisi-persegi.webp
Sisi persegi adalah akar kuadrat dari luasnya.
:::

Mencari sisi dari luas namanya menarik **akar kuadrat**. Sisi persegi seluas 13 ditulis $\sqrt{13}$, kira-kira 3,61. Angka di belakang komanya tidak pernah selesai dan tidak berulang. Bilangan seperti ini disebut **bentuk akar**. Sebaliknya, $\sqrt9$ bukan bentuk akar karena nilainya tepat 3.

:::svg gambar/kubus-akar.svg
latar: gambar/kubus-akar.webp
Untuk kubus, yang dicari rusuknya. Akar pangkat tiga dari 27 adalah 3.
:::

Akar juga bisa ditulis sebagai pangkat. Coba kuadratkan $9^{\frac12}$ dengan aturan pangkat dari pangkat:

$$\left(9^{\frac12}\right)^2 = 9^{\frac12 \times 2} = 9^1 = 9$$

Bilangan positif yang kuadratnya 9 adalah 3. Jadi $9^{\frac12}$ sama dengan $\sqrt9$.

## Rumus dan syaratnya | Penyebut menjadi akar

:::rumus Pangkat pecahan
$$a^{\frac{1}{n}} = \sqrt[n]{a}$$
$$a^{\frac{m}{n}} = \left(\sqrt[n]{a}\right)^m$$

Berlaku untuk $a > 0$. Penyebutnya menjadi akar, pembilangnya menjadi pangkat.
:::

## Contoh bertahap | Tarik akarnya dulu

:::bertahap
### Akar, lalu pangkat
Hitung $27^{\frac23}$.
1. Penyebutnya 3, jadi tarik akar pangkat tiga: $\sqrt[3]{27} = 3$.
2. Pembilangnya 2, jadi kuadratkan: $3^2 = 9$.
3. Kalau dipangkatkan dulu, kamu harus mencari $\sqrt[3]{729}$. Hasilnya tetap 9, tetapi angkanya jauh lebih besar.
### Isi langkahnya
Hitung $16^{\frac34}$.
1. Penyebutnya 4, jadi cari bilangan yang dipangkatkan 4 menghasilkan 16: [[2]]
2. Pembilangnya 3, jadi pangkatkan tiga. Hasilnya [[8]]
### Rusuk akuarium
Akuarium berbentuk kubus berisi penuh 125 dm³ air. Berapa panjang rusuk bagian dalamnya?
jawab: 5
satuan: dm
keliru: 11,2 | Itu akar kuadrat. Untuk kubus, pakai akar pangkat tiga.
keliru: 41,7 | Akar pangkat tiga bukan pembagian dengan 3.
bahas: $\sqrt[3]{125} = 5$, karena $5^3 = 125$. Rusuknya 5 dm.
:::

## Jebakan umum | Akar bukan pembagian

:::jebakan
### Dibagi dua
salah: $\sqrt{30} = 15$, separuh dari 30
benar: $\sqrt{30}$ di antara 5 dan 6
$15 \times 15 = 225$, jauh dari 30.
### Pangkat pecahan dikalikan
salah: $27^{\frac23} = 18$, hasil dari $27 \times \frac23$
benar: $27^{\frac23} = 9$
Pangkat pecahan berarti akar dan pangkat, bukan perkalian.
:::

## Cek | Uji pemahamanmu

:::cek
Bilangan $\sqrt{30}$ terletak di antara …

- [ ] 4 dan 5
- [x] 5 dan 6
- [ ] 6 dan 7
- [ ] 14 dan 16

Petunjuk: Cari dua bilangan kuadrat yang mengapit 30.
Pembahasan: $5^2 = 25$ dan $6^2 = 36$. Karena $25 < 30 < 36$, nilai $\sqrt{30}$ di antara 5 dan 6, kira-kira 5,48. Bilangan 14 dan 16 ada di sekitar $30 : 2 = 15$, padahal akar bukan pembagian dengan 2.
:::

:::cek
Nilai dari $32^{\frac25}$ adalah …

- [ ] $2$
- [x] $4$
- [ ] $12,8$
- [ ] $64$

Petunjuk: Bilangan berapa yang dipangkatkan 5 menghasilkan 32?
Pembahasan: $\sqrt[5]{32} = 2$ karena $2^5 = 32$. Lalu $2^2 = 4$. Pilihan $2$ lupa dikuadratkan, dan $12,8$ berasal dari $32 \times \frac25$.
:::

:::cek
Sebuah persegi luasnya 0,49 m². Panjang sisinya …

- [ ] 0,07 m
- [ ] 0,245 m
- [x] 0,7 m
- [ ] 7 m

Petunjuk: Bilangan mana yang dikalikan dengan dirinya sendiri menghasilkan 0,49?
Pembahasan: $0,7 \times 0,7 = 0,49$. Hasil 0,245 muncul kalau luasnya dibagi dua.
:::
