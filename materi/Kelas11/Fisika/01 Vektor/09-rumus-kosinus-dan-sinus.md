---
judul: Rumus Kosinus dan Sinus
soal: 8, 9 | 8, 9, 16 | 7, 8
ringkas: Dua kapal tunda menarik 300 kN dan 500 kN, tetapi gabungannya bukan 800 kN. Sudut di antara kedua talinya ikut menentukan.
pola: sains
sampul: gambar/tunda.webp
skrip: vektor
---

## Masalah | Dua kapal tunda

![Dua kapal tunda jingga menarik kapal peti kemas dengan dua tali yang mengapit sudut](gambar/tunda.webp)

Kapal peti kemas ini ditarik 300 kN dan 500 kN. Sudut di antara kedua talinya 60°.

:::tanya
Berapa tarikan gabungannya?
:::

## Tebak dulu | Sudutnya bukan 90°

:::tebak gabungan
Kalau sudutnya 90°, Pythagoras memberi 583 kN. Pada sudut 60°, tarikan gabungannya …
- kurang dari 583 kN
- tetap 583 kN
- * lebih dari 583 kN
terbukti: Tarikannya 700 kN. Makin kecil sudutnya, makin searah kedua tarikan.
meleset: Lebih besar, yaitu 700 kN. Makin kecil sudutnya, makin searah kedua tarikan.
:::

## Simulasi | Atur sudut talinya

:::alat tunda Dua kapal tunda
Batang hijau adalah tambahan untuk Pythagoras. Garis merah putus-putus berarti tambahannya negatif.
misi: siku | Buat tambahannya nol
misi: kecil | Buat tarikan gabungan lebih kecil dari tarikan kapal 2
misi: sama | Samakan kedua tarikan, lalu buat gabungannya tepat 300 kN
:::

## Konsep dan contoh | Pythagoras dan tambahannya

:::rumus Rumus kosinus
$$R^2 = F_1^2 + F_2^2 + 2F_1F_2\cos\theta$$
$\theta$ adalah sudut apit saat kedua pangkalnya berimpit.
:::

Selisih dua vektor adalah diagonal yang lain, dan tanda tambahannya menjadi minus.

:::svg gambar/dua-diagonal.svg
Besar $\vec{A} - \vec{B}$ dihitung dari $A^2 + B^2 - 2AB\cos\theta$, lalu diakarkan.
:::

:::tips Dua gaya yang sama besar
| Sudut apit | Resultan | Sudut ke tiap gaya |
|---|---|---|
| 60° | $F\sqrt{3}$ | 30° |
| 90° | $F\sqrt{2}$ | 45° |
| 120° | $F$ | 60° |
:::

Kalau besarnya berbeda, resultannya condong ke gaya yang lebih besar.

:::svg gambar/pasangan-sinus.svg
Setiap sisi berpasangan dengan sudut di seberangnya, yang warnanya sama. Nilai $\sin(180^\circ - \theta)$ sama dengan $\sin\theta$.
:::

:::rumus Rumus sinus
$$\frac{F_1}{\sin\beta} = \frac{R}{\sin\theta}$$
$\beta$ adalah sudut antara resultan dan $F_2$.
:::

:::bertahap
### Besar dan arah
Gaya $F_1 = 5$ N dan $F_2 = 16$ N mengapit sudut 60°. Tentukan resultan dan sudutnya terhadap $F_2$.
1. Tambahannya $2 \times 5 \times 16 \times \cos 60^\circ = 80$.
2. $R^2 = 25 + 256 + 80 = 361$, jadi $R = 19$ N.
3. $\sin\beta = \frac{5 \sin 60^\circ}{19} \approx 0,23$, jadi $\beta \approx 13^\circ$.
### Sudut tumpul
Gaya 8 N dan 5 N mengapit sudut 120°.
1. $\cos 120^\circ = -\frac{1}{2}$, jadi tambahannya $-$ [[40]].
2. $R^2 = 64 + 25 - 40 =$ [[49]].
3. $R =$ [[7]] N, lebih kecil dari 8 N.
### Coba sendiri
Dua perahu berangkat dari dermaga yang sama dengan arah yang mengapit sudut 60°. Perahu A menempuh 11 km dan perahu B 35 km. Berapa km jarak kedua perahu itu?
jawab: 31
satuan: km
keliru: 46 | Itu jaraknya kalau mereka berlawanan arah.
keliru: 24 | Itu jaraknya kalau mereka searah.
bahas: Jaraknya adalah besar selisih kedua perpindahan: $\sqrt{121 + 1.225 - 385} = \sqrt{961} = 31$ km.
:::

## Di dunia nyata | Sudut yang menentukan

:::nyata
### Kapal tunda di Indonesia
ikon: dorong
Sebuah pengelola pelabuhan memesan kapal tunda dengan [daya tarik 35, 40, dan 60 ton](https://www.rivieramm.com/opinion/indonesian-port-operator-invests-in-15-new-tugs-24952).
### Molekul air
ikon: tetes
Kedua ikatannya [mengapit sudut 104,5°](https://chem.libretexts.org/Courses/University_of_Florida/CHM2047%3A_One-Semester_General_Chemistry_%28Kleiman%29/05%3A_Molecular_Structure_and_Geometry/5.05%3A_Geometry_and_Molecular_Polarity), jadi resultannya tidak nol dan air bersifat polar. Di karbon dioksida sudutnya 180° dan resultannya nol.
:::

## Cek | Uji pemahamanmu

:::cek
Dua gaya, masing-masing 12 N, mengapit sudut 60°. Besar resultannya …

- [ ] 12 N
- [x] $12\sqrt{3}$ N
- [ ] $12\sqrt{2}$ N
- [ ] 24 N

Petunjuk: $\cos 60^\circ = \frac{1}{2}$.
Pembahasan: $R^2 = 144 + 144 + 144 = 432$, jadi $R = \sqrt{432} = 12\sqrt{3}$ N.
:::

:::cek
Gaya 3 N dan 8 N mengapit sudut 120°. Besar resultannya …

- [x] 7 N
- [ ] 11 N
- [ ] $\sqrt{97}$ N
- [ ] $\sqrt{73}$ N

Petunjuk: Kosinus sudut tumpul bernilai negatif.
Pembahasan: $R^2 = 9 + 64 - 24 = 49$, jadi $R = 7$ N.
:::

:::cek
Dua gaya mengapit sudut $\theta$. Resultannya lebih kecil daripada hasil Pythagoras kalau $\theta$ …

- [ ] 30°
- [ ] 60°
- [x] 100°
- [ ] 90°

Petunjuk: Perhatikan tanda $\cos\theta$.
Pembahasan: Hanya $\cos 100^\circ$ yang negatif, jadi tambahannya mengurangi.
:::
