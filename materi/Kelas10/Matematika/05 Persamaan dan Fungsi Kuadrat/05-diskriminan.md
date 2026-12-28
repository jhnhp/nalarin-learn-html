---
judul: Diskriminan
soal: 4, 9, 10
ringkas: Satu bilangan kecil di dalam rumus ABC sudah cukup untuk tahu ada berapa jawabannya, sebelum menghitung akarnya.
pola: matematika
sampul: gambar/air-mancur.webp
skrip: kuadrat
---

## Teka-teki | Lampu mana yang basah?

![Air mancur di taman; semburannya melengkung dari tepi kolam menuju ke tengah](gambar/air-mancur.webp)

Seutas kabel lampu akan dibentangkan mendatar melintasi semburan air mancur.

:::tebak kabel
Kabelnya dinaikkan sedikit demi sedikit. Berapa titik yang terkena air?
- Selalu dua titik
- * Mula-mula dua, lalu satu, lalu tidak ada
- Makin tinggi makin banyak
terbukti: Di bawah puncak kabel dilewati saat air naik dan saat air turun. Di puncak hanya sekali.
meleset: Di bawah puncak, kabel dilewati dua kali: saat air naik dan saat turun. Tepat di puncak hanya sekali, dan di atasnya tidak pernah.
:::

## Cari polanya | Naikkan kabelnya

Ketinggian semburan ini $y = -0,2x^2 + 1,6x$, dengan $x$ jarak mendatar dalam meter. Letak titik basahnya adalah akar $x^2 - 8x + 5h = 0$.

:::alat mancur Kabel lampu dan semburan air
Angka tinggi dan jaraknya contoh.
misi: duaenam | Buat lampunya basah tepat di 2 m dan 6 m
misi: satu | Buat hanya satu titik yang basah
misi: nol | Selamatkan semua lampu
:::

Perhatikan nilai $b^2 - 4ac$ setiap kali jumlah titiknya berubah.

## Kenapa begitu | Bilangan di bawah tanda akar

Di rumus ABC, $b^2 - 4ac$ berada di bawah tanda akar. Kalau positif, $\pm$ menghasilkan dua nilai berbeda. Kalau nol, tidak ada yang ditambah atau dikurangi, jadi kedua akarnya sama. Kalau negatif, tidak ada bilangan real yang kuadratnya negatif.

## Rumus dan syaratnya | Tiga kemungkinan

:::rumus Diskriminan
$$D = b^2 - 4ac$$
:::

:::svg gambar/tiga-diskriminan.svg
Titik potong parabola dengan sumbu $x$ adalah akar persamaannya.
:::

| Nilai $D$ | Akar persamaannya |
|---|---|
| Positif | Dua akar real yang berbeda |
| Nol | Dua akar real yang kembar |
| Negatif | Tidak ada akar real |

:::info Kenapa disebut tidak real?
Buku menyebut akar saat $D$ negatif sebagai akar imajiner. Bilangan seperti itu tidak punya tempat di garis bilangan, dan baru dipelajari lebih lanjut nanti.
:::

## Contoh bertahap | Tanpa menghitung akarnya

:::bertahap
### Ada berapa akarnya?
Tentukan banyak akar real $3x^2 - 2x - 4 = 0$.
1. Tulis $a = 3$, $b = -2$, dan $c = -4$.
2. $D = (-2)^2 - 4 \times 3 \times (-4) = 4 + 48 = 52$.
3. $D$ positif, jadi ada dua akar real yang berbeda.
### Akar yang kembar
Tentukan jenis akar $4x^2 - 12x + 9 = 0$.
1. $b^2 =$ [[144]]
2. $4ac =$ [[144]]
3. $D =$ [[0]], jadi kedua akarnya sama, yaitu $x = \frac{12}{8} = \frac32$.
### Mencari bilangan yang hilang
Persamaan $x^2 + 10x + k = 0$ punya akar kembar. Berapa nilai $k$?
jawab: 25
keliru: 100 | 100 adalah $b^2$. Masih harus dibagi 4.
keliru: 5 | 5 adalah separuh dari 10. Kuadratkan dulu.
bahas: Akar kembar berarti $D = 0$. Jadi $100 - 4k = 0$ dan $k = 25$.
:::

## Jebakan umum | Tanda yang membalik kesimpulan

:::jebakan
### Kuadrat bilangan negatif
salah: $b = -5$, jadi $b^2 = -25$
benar: $b^2 = (-5)^2 = 25$
### Mengurangi bilangan negatif
salah: $9 - 4 \times 2 \times (-3) = 9 - 24$
benar: $9 - 4 \times 2 \times (-3) = 9 + 24$
Kalau $a$ dan $c$ berbeda tanda, $D$ pasti positif.
:::

## Cek | Uji pemahamanmu

:::cek
Diskriminan $x^2 - 7x + 5 = 0$ adalah …

- [ ] 69
- [ ] 44
- [x] 29
- [ ] $-69$

Petunjuk: $b = -7$, dan kuadratnya positif.
Pembahasan: $D = (-7)^2 - 4 \times 1 \times 5 = 49 - 20 = 29$.
:::

:::cek
Persamaan yang tidak punya akar real adalah …

- [ ] $x^2 - 4x - 7 = 0$
- [x] $2x^2 + 3x + 4 = 0$
- [ ] $x^2 + 6x + 9 = 0$
- [ ] $3x^2 - 5x + 1 = 0$

Petunjuk: Cari yang diskriminannya negatif.
Pembahasan: Untuk $2x^2 + 3x + 4 = 0$, $D = 9 - 32 = -23$. Yang pertama 44, yang ketiga 0, dan yang keempat 13.
:::

:::cek
Supaya $x^2 - 6x + m = 0$ punya dua akar real yang berbeda, nilai $m$ harus …

- [ ] sama dengan 9
- [ ] lebih dari 9
- [ ] kurang dari 36
- [x] kurang dari 9

Petunjuk: Dua akar berbeda berarti $D$ positif.
Pembahasan: $36 - 4m > 0$, jadi $4m < 36$ dan $m < 9$. Kalau tepat 9, akarnya kembar.
:::
