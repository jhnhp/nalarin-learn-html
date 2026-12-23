---
judul: Pangkat sebagai Perkalian Berulang
soal: 5, 13
---
Ambil selembar kertas, lalu lipat menjadi dua. Sekarang ada 2 lapis. Lipat lagi, ada 4 lapis. Berapa lapis setelah 6 kali dilipat?

![Kertas yang belum dilipat satu lapis, dilipat satu kali menjadi 2 lapis, dua kali menjadi 4 lapis, dan tiga kali menjadi 8 lapis](gambar/lipat-kertas.svg "Setiap lipatan mengalikan banyak lapisan dengan 2."){520}

Setiap lipatan mengalikan banyak lapisan dengan 2. Setelah 6 lipatan, banyak lapisannya

$$2 \times 2 \times 2 \times 2 \times 2 \times 2 = 64$$

Bayangkan menulisnya untuk 20 lipatan. Supaya singkat, perkalian berulang ditulis dengan **pangkat**: $2^6 = 64$.

:::definisi Bilangan berpangkat
$$a^n = \underbrace{a \times a \times \dots \times a}_{n \text{ faktor}}$$

$a$ disebut **bilangan pokok** (basis), dan $n$ disebut **pangkat** (eksponen).
:::

Pangkat menghitung *banyaknya faktor*. Jadi $2^6$ bukan $2 \times 6$.

## Kalau bilangan pokoknya negatif

Perhatikan tanda hasilnya:

| Pangkat | Perkalian | Hasil |
|---|---|---:|
| $(-2)^1$ | $-2$ | $-2$ |
| $(-2)^2$ | $(-2)(-2)$ | $4$ |
| $(-2)^3$ | $(-2)(-2)(-2)$ | $-8$ |
| $(-2)^4$ | $(-2)(-2)(-2)(-2)$ | $16$ |

Tandanya bergantian, karena setiap dua faktor negatif menghasilkan bilangan positif. Pangkat **genap** memberi hasil positif, dan pangkat **ganjil** memberi hasil negatif.

:::awas Tanda kurung mengubah hasil
$(-5)^2 = (-5) \times (-5) = 25$, tetapi $-5^2 = -(5 \times 5) = -25$. Tanpa kurung, yang dipangkatkan hanya angka 5.
:::

:::contoh Contoh: ragi di adonan roti
Di adonan yang hangat, banyak sel ragi menjadi dua kali lipat kira-kira setiap 90 menit. Mula-mula ada 10 sel ragi. Berapa banyaknya setelah 6 jam?

1. Samakan satuannya: 6 jam = 360 menit.
2. Hitung berapa kali menjadi dua kali lipat: $360 : 90 = 4$ kali.
3. Empat kali dikali 2 berarti dikali $2^4 = 16$.
4. Kalikan dengan jumlah awalnya: $10 \times 2^4 = 10 \times 16 = 160$.

Jawaban: 160 sel ragi
:::

:::cek
Nilai dari $(-2)^5$ adalah …

- [ ] $-10$
- [ ] $10$
- [x] $-32$
- [ ] $32$

Petunjuk: Ada lima faktor $-2$. Apakah lima bilangan genap atau ganjil?
Pembahasan: $(-2)(-2)(-2)(-2)(-2) = 16 \times (-2) = -32$. Pangkatnya ganjil, jadi hasilnya negatif. $-10$ muncul kalau $-2$ dikalikan 5.
:::

:::cek
Rani mengirim undangan ke 3 teman. Setiap teman meneruskannya ke 3 orang baru, dan begitu seterusnya. Berapa orang baru yang menerima undangan pada putaran ke-4?

- [ ] $12$
- [ ] $27$
- [ ] $64$
- [x] $81$

Petunjuk: Putaran ke-1 ada 3 orang, putaran ke-2 ada $3 \times 3$ orang.
Pembahasan: Pada putaran ke-4 ada $3^4 = 3 \times 3 \times 3 \times 3 = 81$ orang. $12$ muncul kalau 3 dikalikan 4, dan $64$ adalah $4^3$.
:::
