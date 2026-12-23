---
judul: Pangkat Nol dan Pangkat Negatif
soal: 2, 14
---
$2^3$ berarti ada tiga faktor 2. Lalu apa arti $2^0$? Dan apa mungkin ada $2^{-1}$, padahal tidak ada "minus satu faktor"? Jangan menebak dulu. Ikuti polanya.

![Tangga menurun dari 2 pangkat 3 sama dengan 8, lalu 4, 2, 1, setengah, dan seperempat](gambar/tangga-pangkat.svg "Setiap turun satu anak tangga, nilainya dibagi 2."){520}

Setiap kali pangkatnya berkurang 1, nilainya dibagi 2. Pola itu tidak berhenti di $2^1$. Anak tangga berikutnya $2 : 2 = 1$, jadi $2^0 = 1$. Turun lagi, $1 : 2 = \frac12$, jadi $2^{-1} = \frac12$.

:::rumus Pangkat nol dan negatif
$$a^0 = 1$$
$$a^{-n} = \frac{1}{a^n}$$

Berlaku untuk semua $a \ne 0$, karena kita tidak bisa membagi dengan nol.
:::

Sifat pembagian memberi jawaban yang sama. $\dfrac{5^3}{5^3}$ pasti bernilai 1, dan menurut sifat pembagian hasilnya $5^{3-3} = 5^0$.

:::sim sim/pola-pangkat.html 640 Turunkan pangkatnya satu per satu
Ganti bilangan pokoknya menjadi 10, lalu turunkan pangkatnya sampai −3. Berapa nilainya? Coba juga dengan bilangan pokok −2.
:::

:::awas Pangkat negatif bukan bilangan negatif
$2^{-3} = \dfrac{1}{2^3} = \dfrac18$, bukan $-8$. Tanda minus di pangkat berarti *kebalikan*.
:::

:::contoh
Tentukan nilai $2^{-3} + 7^0$.

1. Pangkat negatif menjadi kebalikan: $2^{-3} = \dfrac{1}{2^3} = \dfrac18$.
2. Pangkat nol bernilai 1: $7^0 = 1$.
3. Jumlahkan: $\dfrac18 + 1 = 1\dfrac18$.

Jawaban: $1\frac18$
:::

:::contoh
Tulis $\dfrac{p^{-3}q^2}{p^2q^{-4}}$ tanpa pangkat negatif.

1. Kurangkan pangkat $p$: $p^{-3-2} = p^{-5}$.
2. Kurangkan pangkat $q$: $q^{2-(-4)} = q^{2+4} = q^6$.
3. Ubah pangkat negatifnya: $p^{-5}q^6 = \dfrac{q^6}{p^5}$.

Jawaban: $\dfrac{q^6}{p^5}$
:::

:::cek
Nilai dari $3^{-2}$ adalah …

- [ ] $-9$
- [ ] $-6$
- [x] $\frac19$
- [ ] $\frac16$

Petunjuk: Pangkat negatif berarti kebalikan dari $3^2$.
Pembahasan: $3^{-2} = \dfrac{1}{3^2} = \dfrac19$. $\frac16$ muncul kalau $3^2$ dihitung $3 \times 2$.
:::

:::cek
Bentuk $\dfrac{m^2}{m^5}$ sama dengan …

- [x] $\dfrac{1}{m^3}$
- [ ] $m^3$
- [ ] $-m^3$
- [ ] $m^7$

Petunjuk: Kurangkan pangkatnya, lalu ubah pangkat negatif menjadi kebalikan.
Pembahasan: $m^{2-5} = m^{-3} = \dfrac{1}{m^3}$. Kamu juga bisa mencoret dua faktor $m$ di atas dan di bawah, sehingga tersisa tiga faktor $m$ di bawah.
:::
