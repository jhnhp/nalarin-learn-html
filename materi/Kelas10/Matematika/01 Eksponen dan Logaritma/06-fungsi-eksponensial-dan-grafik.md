---
judul: Grafik Fungsi Eksponen
soal: 14
ringkas: Awalnya landai, lalu tiba-tiba curam. Satu bilangan menentukan grafiknya naik atau turun.
pola: matematika
sampul: gambar/menara-keping.webp
skrip: pangkat
---

## Teka-teki | Tumpukan yang selalu dua kali

![Enam tumpukan keping, masing-masing dua kali lebih tinggi dari sebelumnya](gambar/menara-keping.webp)

Tumpukannya berisi 1, 2, 4, 8, 16, dan 32 keping. Yang keenam saja sudah setinggi 32 keping.

:::tanya
Kalau polanya diteruskan, setinggi apa tumpukan yang kedua puluh?
:::

Tumpukan ke-20 berisi $2^{19} = 524.288$ keping. Kalau setiap keping setebal 2 mm, tingginya lebih dari 1 km.

## Cari polanya | Ubah basisnya

:::alat grafik Bentuk grafiknya
Titik jingga adalah nilai fungsinya di $x = 0$.
misi: sembilan | Buat grafik yang melewati $(0, 1)$ dan $(2, 9)$
misi: turun | Buat grafik yang turun dan memotong sumbu $y$ di 4
misi: lurus | Temukan basis yang membuat grafiknya mendatar
:::

## Kenapa begitu | Dikali, bukan ditambah

Bandingkan garis lurus dengan fungsi eksponen.

| $x$ | 0 | 1 | 2 | 3 | 4 | Setiap langkah |
|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| $2x$ | 0 | 2 | 4 | 6 | 8 | ditambah 2 |
| $2^x$ | 1 | 2 | 4 | 8 | 16 | dikali 2 |

Yang dikali terus tumbuh makin cepat. Kalau pengalinya di antara 0 dan 1, nilainya makin kecil, tetapi tidak pernah menjadi nol.

## Rumus dan syaratnya | Dua bilangan penentu

:::rumus Fungsi eksponen
$$f(x) = k \cdot a^x$$

Syaratnya $a > 0$, $a \neq 1$, dan $k \neq 0$.
:::

| Yang ingin diketahui | Lihat (untuk $k > 0$) |
|---|---|
| Tumbuh, grafiknya naik | $a > 1$ |
| Meluruh, grafiknya turun | $0 < a < 1$ |
| Titik potong sumbu $y$ | $(0, k)$, karena $a^0 = 1$ |
| Titik potong sumbu $x$ | Tidak ada |

Garis $y = 0$ yang terus didekati tetapi tidak pernah disentuh disebut **asimtot**.

## Contoh bertahap | Dari titik ke rumus

:::bertahap
### Mencari rumus
Grafik $f(x) = k \cdot a^x$ melewati $(0, 3)$ dan $(1, 12)$. Tentukan rumusnya.
1. Di $x = 0$ nilainya 3, jadi $k = 3$.
2. Dari $x = 0$ ke $x = 1$, nilainya dikali $\frac{12}{3} = 4$, jadi $a = 4$.
3. Rumusnya $f(x) = 3 \cdot 4^x$.
### Yang meluruh
Grafik $f(x) = k \cdot a^x$ melewati $(0, 80)$ dan $(1, 20)$.
1. Nilai $k$ adalah [[80]].
2. Nilai $a$ adalah $\frac{20}{80}$, atau dalam desimal [[0,25]].
3. Karena $a$ kurang dari 1, grafiknya [[turun]].
### Pangkat minus
Fungsi $f(x) = 5^{-x}$ bisa ditulis $a^x$. Berapa nilai $a$? Tulis dalam bentuk desimal.
jawab: 0,2
keliru: 5 | Minusnya belum dipakai.
keliru: -5 | Basis fungsi eksponen tidak boleh negatif.
bahas: $5^{-x} = \left(5^{-1}\right)^x = \left(\frac15\right)^x$, jadi $a = 0,2$ dan grafiknya turun.
:::

## Jebakan umum | Yang mirip, tetapi lain

:::jebakan
### Peubahnya di bawah
salah: $x^2$ adalah fungsi eksponen
benar: $2^x$ adalah fungsi eksponen
Pada fungsi eksponen, $x$ berada di pangkat. $x^2$ adalah fungsi kuadrat.
### Pengali besar dikira tumbuh
salah: $100 \cdot 0,5^x$ tumbuh karena 100 besar
benar: $100 \cdot 0,5^x$ meluruh karena basisnya kurang dari 1
:::

## Cek | Uji pemahamanmu

:::cek
Fungsi yang menyatakan pertumbuhan eksponen adalah …

- [ ] $f(x) = 6 \cdot 0,9^x$
- [ ] $f(x) = 6x + 2$
- [x] $f(x) = 0,5 \cdot 3^x$
- [ ] $f(x) = 2x^3$

Petunjuk: Cari yang $x$-nya di pangkat dan basisnya lebih dari 1.
Pembahasan: Basis $f(x) = 0,5 \cdot 3^x$ adalah 3, jadi tumbuh. Pengali 0,5 hanya menentukan nilai awalnya.
:::

:::cek
Grafik $f(x) = 7 \cdot 2^x$ memotong sumbu $y$ di …

- [ ] $(0, 0)$
- [ ] $(0, 1)$
- [ ] $(0, 14)$
- [x] $(0, 7)$

Petunjuk: Hitung $f(0)$.
Pembahasan: $f(0) = 7 \times 2^0 = 7 \times 1 = 7$.
:::

:::cek
Fungsi $f(x) = k \cdot a^x$ punya $f(0) = 6$ dan $f(2) = 54$. Nilai $a$ adalah …

- [x] 3
- [ ] 9
- [ ] 24
- [ ] 48

Petunjuk: Dari $x = 0$ ke $x = 2$, nilainya dikali $a$ dua kali.
Pembahasan: $\frac{54}{6} = 9 = a^2$, jadi $a = 3$.
:::
