---
judul: Akar dan Pangkat Pecahan
soal: 8
---
Sebuah lantai berbentuk persegi. Kalau luasnya 9 m², sisinya 3 m karena $3 \times 3 = 9$. Kalau luasnya 13 m², berapa sisinya?

![Persegi seluas 9 bersisi 3, persegi seluas 13 bersisi akar 13, dan persegi seluas 16 bersisi 4](gambar/sisi-persegi.svg "Sisi persegi adalah akar kuadrat dari luasnya."){520}

Mencari sisi dari luas adalah kebalikan dari menguadratkan. Namanya **akar kuadrat**: $\sqrt9 = 3$ karena $3^2 = 9$.

Tidak ada bilangan bulat yang kuadratnya 13, jadi sisinya kita tulis $\sqrt{13}$ m. Nilainya di antara 3 dan 4, kira-kira 3,61. Angka di belakang komanya tidak pernah selesai dan tidak berulang. Bilangan seperti ini disebut **bentuk akar**. Sebaliknya, $\sqrt9$ bukan bentuk akar karena nilainya tepat 3.

## Akar pangkat tiga

Untuk kubus, yang dicari adalah rusuknya. Kebalikan dari pangkat tiga adalah **akar pangkat tiga**.

![Kubus yang tersusun dari 27 kubus satuan, rusuknya 3](gambar/kubus-akar.svg "Akar pangkat tiga dari 27 adalah 3."){520}

## Akar sebagai pangkat pecahan

Berapa nilai $9^{\frac12}$? Kuadratkan saja, lalu pakai sifat pangkat dari pangkat:

$$\left(9^{\frac12}\right)^2 = 9^{\frac12 \times 2} = 9^1 = 9$$

Bilangan positif yang kuadratnya 9 adalah 3. Jadi $9^{\frac12}$ tidak lain adalah $\sqrt9$.

:::rumus Pangkat pecahan
$$a^{\frac{1}{n}} = \sqrt[n]{a}$$
$$a^{\frac{m}{n}} = \left(\sqrt[n]{a}\right)^m$$

Berlaku untuk $a > 0$. Penyebutnya menjadi akar, pembilangnya menjadi pangkat.
:::

:::contoh
Hitung $27^{\frac23}$.

1. Penyebutnya 3, jadi tarik akar pangkat tiga: $\sqrt[3]{27} = 3$.
2. Pembilangnya 2, jadi kuadratkan: $3^2 = 9$.

Jawaban: 9
:::

:::tips Tarik akarnya dulu
Kalau dipangkatkan dulu, kamu harus mencari $\sqrt[3]{27^2} = \sqrt[3]{729}$. Hasilnya sama, tetapi angkanya jauh lebih besar.
:::

:::awas Pangkat pecahan bukan perkalian
$27^{\frac23}$ bukan $27 \times \frac23 = 18$.
:::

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
