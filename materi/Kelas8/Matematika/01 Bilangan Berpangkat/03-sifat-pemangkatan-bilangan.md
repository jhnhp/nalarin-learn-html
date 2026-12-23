---
judul: Pangkat dari Pangkat
soal: 7, 16
---
Apa artinya $(5^2)^3$? Pangkat 3 di luar kurung berarti ada tiga faktor. Setiap faktornya adalah $5^2$, yang berisi dua angka 5.

![Tiga kelompok yang masing-masing berisi dua faktor 5, seluruhnya enam faktor 5](gambar/kelompok-pangkat.svg "Kelompok di dalam kelompok: banyak faktornya dikalikan."){520}

Tiga kelompok berisi dua faktor menghasilkan $3 \times 2 = 6$ faktor. Jadi pangkatnya **dikalikan**: $(5^2)^3 = 5^6$.

Kalau di dalam kurung ada perkalian, setiap faktornya ikut dipangkatkan:

$$(2 \times 5)^3 = (2 \times 5)(2 \times 5)(2 \times 5) = 2^3 \times 5^3$$

:::rumus Memangkatkan bilangan berpangkat
$$\left(a^m\right)^n = a^{m \times n}$$
$$(a \times b)^n = a^n \times b^n$$
$$\left(\frac{a}{b}\right)^n = \frac{a^n}{b^n}, \quad b \ne 0$$
:::

:::awas Angka di depan huruf ikut dipangkatkan
$(3x)^2 = 3^2 \times x^2 = 9x^2$, bukan $3x^2$.
:::

:::contoh
Sederhanakan $(3x^2)^3 \times x^5$.

1. Pangkatkan setiap faktor di dalam kurung: $(3x^2)^3 = 3^3 \times (x^2)^3$.
2. Kalikan pangkatnya: $(x^2)^3 = x^6$, sehingga hasilnya $27x^6$.
3. Kalikan dengan $x^5$: $27x^6 \times x^5 = 27x^{11}$.

Jawaban: $27x^{11}$
:::

## Mencari pangkat yang belum diketahui

Kalau dua bilangan berpangkat nilainya sama dan bilangan pokoknya juga sama, pangkatnya pasti sama. Jadi untuk mencari pangkat, **samakan dulu bilangan pokoknya**.

:::contoh
Tentukan nilai $x$ jika $9^x = 3^{x+4}$.

1. Tulis $9$ sebagai pangkat 3: $9 = 3^2$, sehingga $9^x = (3^2)^x = 3^{2x}$.
2. Sekarang bilangan pokoknya sama: $3^{2x} = 3^{x+4}$.
3. Samakan pangkatnya: $2x = x + 4$, jadi $x = 4$.
4. Periksa: $9^4 = 6.561$ dan $3^{4+4} = 3^8 = 6.561$. Cocok.

Jawaban: $x = 4$
:::

:::cek
Bentuk sederhana dari $(2y^4)^3$ adalah …

- [ ] $2y^{12}$
- [ ] $6y^{12}$
- [ ] $8y^7$
- [x] $8y^{12}$

Petunjuk: Angka 2 juga dipangkatkan tiga. Lalu pangkat $y$ dikalikan, bukan dijumlahkan.
Pembahasan: $2^3 \times (y^4)^3 = 8y^{12}$. $2y^{12}$ muncul kalau angka 2 lupa dipangkatkan, dan $8y^7$ kalau pangkatnya dijumlahkan.
:::

:::cek
Jika $5^{x+2} = 625$, nilai $x$ adalah …

- [ ] $1$
- [x] $2$
- [ ] $4$
- [ ] $6$

Petunjuk: $625 = 5 \times 5 \times 5 \times 5$.
Pembahasan: $625 = 5^4$, jadi $x + 2 = 4$ dan $x = 2$. Angka $4$ adalah nilai $x + 2$, bukan $x$.
:::
