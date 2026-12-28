---
judul: Dari Grafik ke Rumus
soal: 12, 13
ringkas: Lengkung jembatan bisa ditulis sebagai rumus, asalkan kamu tahu puncaknya dan satu titik lagi.
pola: matematika
sampul: gambar/jembatan.webp
skrip: kuadrat
lama: bentuk-puncak-vertex-form
---

## Teka-teki | Setiap tiang harus pas

![Jembatan lengkung baja merah di atas sungai, dengan tiang-tiang tegak yang panjangnya berbeda](gambar/jembatan.webp)

Tiang jembatan ini panjangnya berbeda-beda, dan semuanya dipotong di pabrik sebelum dipasang. Perancangnya butuh rumus lengkungnya.

:::tanya
Apa saja yang perlu diukur supaya rumusnya bisa ditulis?
:::

## Cari polanya | Tempelkan parabolanya

:::alat cocok Jembatan, kabel, dan antena
Pindahkan puncaknya dulu dengan $h$ dan $k$, baru atur $a$. Bentuknya disederhanakan.
misi: lengkung | Tempelkan parabola di jembatan lengkung
misi: gantung | Tempelkan parabola di kabel jembatan gantung
misi: antena | Tempelkan parabola di piring antena
:::

## Kenapa begitu | Puncak adalah tempat kuadratnya nol

Rumus di alat itu berbentuk $y = a(x - h)^2 + k$. Saat $x = h$, bagian kuadratnya nol, jadi nilainya tepat $k$. Itulah puncaknya. Di tempat lain, $a$ menentukan secepat apa grafiknya menjauh dari puncak.

Dari $y = x^2$, grafiknya digeser $h$ ke samping dan $k$ ke atas.

## Rumus dan syaratnya | Pilih bentuk yang paling cocok

| Yang diketahui | Mulai dari |
|---|---|
| Puncak $(h, k)$ | $f(x) = a(x - h)^2 + k$ |
| Memotong sumbu $x$ di $p$ dan $q$ | $f(x) = a(x - p)(x - q)$ |
| Tiga titik lain | $f(x) = ax^2 + bx + c$ |

Pada dua bentuk pertama, masih dibutuhkan **satu titik lagi** untuk mencari $a$.

## Contoh bertahap | Cari a dengan satu titik

:::bertahap
### Puncaknya diketahui
Puncaknya $(3, -4)$ dan grafiknya melalui $(1, 4)$.
1. Mulai dari $f(x) = a(x - 3)^2 - 4$.
2. Masukkan $(1, 4)$: $4a - 4 = 4$, jadi $a = 2$.
3. $f(x) = 2(x - 3)^2 - 4 = 2x^2 - 12x + 14$
### Titik potongnya diketahui
Grafiknya memotong sumbu $x$ di $-2$ dan 4, dan melalui $(0, -4)$.
1. Mulai dari $f(x) = a(x + 2)(x - 4)$.
2. Di $x = 0$ nilainya [[-8]] kali $a$.
3. Nilai itu harus $-4$, jadi $a =$ [[0,5|1/2]].
4. $f(x) = \frac12(x + 2)(x - 4) = \frac12x^2 - x - 4$
### Coba sendiri
Puncaknya $(-1, 5)$ dan grafiknya melalui $(1, -3)$. Berapa nilai $a$?
jawab: -2
keliru: 2 | Titiknya lebih rendah dari puncak, jadi grafiknya terbuka ke bawah.
keliru: -8 | $-8$ masih dibagi dengan $(1 + 1)^2$, yaitu 4.
bahas: $a(1 + 1)^2 + 5 = -3$, jadi $4a = -8$ dan $a = -2$.
:::

:::contoh Kalau hanya ada tiga titik
Fungsi kuadrat melalui $(0, 3)$, $(1, 2)$, dan $(2, 5)$. Tentukan rumusnya.

1. Masukkan $x = 0$: $c = 3$.
2. Masukkan $x = 1$: $a + b + 3 = 2$, jadi $a + b = -1$.
3. Masukkan $x = 2$: $4a + 2b + 3 = 5$, jadi $2a + b = 1$.
4. Kurangkan kedua persamaan: $a = 2$, lalu $b = -3$.

Jawaban: $f(x) = 2x^2 - 3x + 3$
:::

## Jebakan umum | Dua yang paling sering

:::jebakan
### Tanda h
salah: Puncak $(2, 7)$ ditulis $a(x + 2)^2 + 7$
benar: $a(x - 2)^2 + 7$
Periksa: kuadratnya harus nol saat $x = 2$.
### Menganggap a selalu 1
salah: Memotong sumbu $x$ di 1 dan 5, jadi $f(x) = (x - 1)(x - 5)$
benar: $f(x) = a(x - 1)(x - 5)$
Banyak parabola yang melewati kedua titik itu.
:::

## Cek | Uji pemahamanmu

:::cek
Grafik $y = (x + 4)^2 - 1$ diperoleh dari $y = x^2$ dengan menggeser …

- [x] 4 ke kiri dan 1 ke bawah
- [ ] 4 ke kanan dan 1 ke bawah
- [ ] 4 ke kiri dan 1 ke atas
- [ ] 1 ke kiri dan 4 ke bawah

Petunjuk: Di mana bagian kuadratnya nol?
Pembahasan: Kuadratnya nol di $x = -4$ dan nilainya $-1$, jadi puncaknya pindah ke $(-4, -1)$.
:::

:::cek
Grafik memotong sumbu $x$ di $-3$ dan 1, serta memotong sumbu $y$ di 6. Rumusnya adalah …

- [ ] $f(x) = x^2 + 2x - 3$
- [ ] $f(x) = 2x^2 + 4x - 6$
- [ ] $f(x) = -2x^2 + 4x + 6$
- [x] $f(x) = -2x^2 - 4x + 6$

Petunjuk: Mulai dari $a(x + 3)(x - 1)$, lalu masukkan $x = 0$.
Pembahasan: Di $x = 0$ nilainya $-3a = 6$, jadi $a = -2$. Hasilnya $-2(x + 3)(x - 1) = -2x^2 - 4x + 6$.
:::

:::cek
Puncak sebuah parabola $(0, 9)$ dan grafiknya melalui $(3, 0)$. Rumusnya adalah …

- [ ] $f(x) = x^2 + 9$
- [x] $f(x) = -x^2 + 9$
- [ ] $f(x) = (x - 9)^2$
- [ ] $f(x) = -3x^2 + 9$

Petunjuk: Karena $h = 0$, bentuknya $ax^2 + 9$.
Pembahasan: Masukkan $(3, 0)$: $9a + 9 = 0$, jadi $a = -1$.
:::
