---
judul: Memenuhi Semuanya
soal: 9, 14, 16
ringkas: Feri punya dua batas sekaligus. Rencana yang boleh berangkat hanya yang berada di irisan kedua daerahnya.
pola: matematika
sampul: gambar/feri.webp
skrip: sistem-linear
---

## Teka-teki | Berapa mobil yang boleh naik?

![Feri kecil di laut membawa tiga mobil dan enam motor](gambar/feri.webp)

Dek feri ini terdiri atas 15 petak. Satu mobil memakai 3 petak, satu motor 1 petak. Awaknya hanya sanggup mengikat 9 kendaraan.

:::tebak naik
Mana yang boleh berangkat?
- 5 mobil dan 2 motor
- 2 mobil dan 8 motor
- * 3 mobil dan 6 motor
terbukti: Petaknya $9 + 6 = 15$, dan kendaraannya 9. Dua-duanya pas.
meleset: 3 mobil dan 6 motor. Pilihan pertama butuh 17 petak, dan pilihan kedua berisi 10 kendaraan.
:::

## Cari polanya | Dua batas, satu daerah

:::alat feri Atur muatannya
Titik hijau berarti kedua batasnya terpenuhi.
misi: penuh | Pakai semua petak dan semua jatah kendaraan
misi: mobil | Muat mobil sebanyak mungkin
misi: satu | Buat muatan yang petaknya cukup, tetapi kendaraannya terlalu banyak
:::

Titik $(3, 6)$ berada tepat di perpotongan kedua garis. Di situlah kedua batas habis bersamaan.

## Kenapa begitu | Irisan, bukan gabungan

Memenuhi satu syarat saja tidak cukup. Titiknya harus berada di daerah pertama **dan** di daerah kedua. Banyak kendaraan juga tidak mungkin negatif, jadi $x \geq 0$ dan $y \geq 0$ ikut menjadi syarat.

## Rumus dan syaratnya | Daerah dan titik pojoknya

:::definisi Daerah penyelesaian sistem
Himpunan titik yang memenuhi **semua** pertidaksamaan, yaitu irisan daerah masing-masing. Pojoknya disebut **titik pojok**.
:::

Titik pojok dicari dari dua garis yang bertemu di sana. Setelah itu, uji ke semua pertidaksamaan lain. Perpotongan yang melanggar satu saja bukan titik pojok.

:::alat irisan Tambah syaratnya satu per satu
misi: tiga | Buat daerah berbentuk segitiga
misi: lima | Buat daerah segi lima
misi: kosong | Buat daerah yang kosong
:::

## Contoh bertahap | Semua pojoknya

:::bertahap
### Daerah feri
Tentukan titik pojok $3x + y \leq 15$, $x + y \leq 9$, $x \geq 0$, $y \geq 0$.
1. Di sumbu $x$: garis pertama di $(5, 0)$ dan garis kedua di $(9, 0)$. Yang memenuhi semuanya $(5, 0)$.
2. Di sumbu $y$: $(0, 15)$ dan $(0, 9)$. Yang memenuhi $(0, 9)$.
3. Kedua garis: $2x = 6$, jadi $x = 3$ dan $y = 6$.
4. Titik pojoknya $(0, 0)$, $(5, 0)$, $(3, 6)$, dan $(0, 9)$.
### Cari perpotongannya
Tentukan titik pojok $x + y \leq 7$, $x + 3y \leq 15$, $x \geq 0$, $y \geq 0$.
1. Yang di sumbu $x$ adalah ([[7]], 0).
2. Yang di sumbu $y$ adalah (0, [[5]]).
3. Kurangkan kedua garis: $2y = 8$, jadi $y =$ [[4]] dan $x =$ [[3]].
### Luas segitiganya
Daerah $y \geq 2$, $y \leq x$, dan $x \leq 8$ berbentuk segitiga. Berapa luasnya?
jawab: 18
keliru: 36 | Luas segitiga masih dibagi dua.
keliru: 32 | Alas dan tingginya diukur dari $y = 2$, bukan dari titik asal.
bahas: Pojoknya $(2, 2)$, $(8, 2)$, dan $(8, 8)$. Alasnya 6 dan tingginya 6, jadi luasnya $\frac12 \times 6 \times 6 = 18$.
:::

## Jebakan umum | Pojok yang palsu

:::jebakan
### Semua titik potong dianggap pojok
salah: $(9, 0)$ titik pojok, karena berada di garis $x + y = 9$
benar: $(9, 0)$ bukan titik pojok, karena $3 \times 9 + 0 = 27$ lebih dari 15
### Cukup memenuhi salah satu
salah: $(0, 12)$ boleh, karena petaknya hanya 12
benar: $(0, 12)$ tidak boleh, karena kendaraannya lebih dari 9
:::

## Cek | Uji pemahamanmu

:::cek
Titik yang **tidak** memenuhi $y \leq 2x$ dan $x + y \leq 9$ adalah …

- [ ] $(2, 3)$
- [ ] $(4, 4)$
- [x] $(3, 7)$
- [ ] $(5, 1)$

Petunjuk: Uji setiap titik ke kedua pertidaksamaan.
Pembahasan: Untuk $(3, 7)$, $7 \leq 6$ salah. Jumlahnya juga 10, lebih dari 9.
:::

:::cek
Daerah $2x + y \leq 10$, $x + y \leq 6$, $x \geq 0$, $y \geq 0$ memiliki titik pojok berikut, kecuali …

- [ ] $(5, 0)$
- [ ] $(4, 2)$
- [ ] $(0, 6)$
- [x] $(6, 0)$

Petunjuk: Uji ke pertidaksamaan yang garisnya tidak melalui titik itu.
Pembahasan: $(6, 0)$ berada di garis $x + y = 6$, tetapi $2 \times 6 + 0 = 12$ lebih dari 10.
:::

:::cek
Luas daerah $3x + 4y \leq 24$, $x \geq 0$, $y \geq 0$ adalah …

- [x] 24
- [ ] 48
- [ ] 12
- [ ] 14

Petunjuk: Cari titik potong garisnya dengan kedua sumbu.
Pembahasan: Titik potongnya $(8, 0)$ dan $(0, 6)$, jadi luasnya $\frac12 \times 8 \times 6 = 24$.
:::
