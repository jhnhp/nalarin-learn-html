---
judul: Kesetimbangan dan Tegangan Tali
soal: 15, 16, 20 | 15, 19, 20 | 15
ringkas: Tas 100 N digantung di tengah tali. Makin lurus talinya ditarik, makin dekat talinya dengan putus.
pola: sains
sampul: gambar/perkemahan.webp
skrip: vektor
---

## Masalah | Tali yang terlalu lurus

![Ransel jingga digantung di tengah tali di antara dua pohon, dan seorang anak menarik ujung talinya](gambar/perkemahan.webp)

Tas makanan 100 N digantung di tengah tali supaya tidak diambil monyet. Talinya ditarik sampai hampir lurus, lalu putus.

:::tanya
Kenapa tali yang lebih lurus malah putus, padahal tasnya sama?
:::

## Tebak dulu | Tegangan di dua sisi

:::tebak tegangan
Kalau talinya hampir lurus, tegangan di tiap sisinya …
- 50 N, karena beratnya dibagi dua
- 100 N, sama dengan berat tasnya
- * jauh lebih besar dari 100 N
terbukti: Pada sudut 2° saja, tegangannya sudah lebih dari 1.400 N.
meleset: Jauh lebih besar. Pada sudut 2°, tegangannya sudah lebih dari 1.400 N.
:::

## Simulasi | Kencangkan talinya

:::alat tali-kemah Tas di tengah tali
Tarik talinya makin lurus dan perhatikan panjang kedua panahnya.
misi: sama | Buat tegangan tiap sisi sama dengan berat tasnya
misi: putus | Tarik talinya sampai putus
misi: batas | Cari sudut terkecil yang masih aman
:::

## Konsep dan contoh | Resultannya nol

Tasnya diam, jadi semua gaya di simpul talinya saling meniadakan. Simpul itu dianggap **partikel**, yaitu titik yang ukurannya diabaikan.

:::rumus Syarat setimbang
$$\sum F_x = 0$$
$$\sum F_y = 0$$
:::

:::svg gambar/simpul-papan.svg
Tali yang lebih curam menahan gaya lebih besar, jadi ia yang putus lebih dulu.
:::

:::bertahap
### Dua tali
Papan 200 N pada gambar di atas tergantung diam. Tentukan tegangan kedua talinya.
1. Mendatar: $T_1\cos 30^\circ = T_2\cos 60^\circ$, jadi $T_2 = T_1\sqrt{3}$.
2. Tegak: $T_1\sin 30^\circ + T_2\sin 60^\circ = 200$.
3. $\frac{1}{2}T_1 + \frac{3}{2}T_1 = 200$, jadi $T_1 = 100$ N.
4. $T_2 = 100\sqrt{3} \approx 173$ N.
### Satu tali mendatar
Pot 2 kg ditahan tali mendatar ($T_1$) dan tali yang miring 30° dari mendatar ($T_2$). Pakai $g = 10$ m/s².
1. Beratnya $2 \times 10 =$ [[20]] N.
2. Tegak: $T_2\sin 30^\circ = 20$, jadi $T_2 =$ [[40]] N.
3. Mendatar: $T_1 = 40\cos 30^\circ \approx$ [[34,6]] N.
### Coba sendiri
Sebuah tiang ditarik kabel mendatar 240 N. Di sisi lain, tali penahannya membentuk sudut 53° dengan tanah ($\cos 53^\circ \approx 0,6$). Berapa tegangan tali penahan supaya gaya mendatarnya nol?
jawab: 400
satuan: N
keliru: 240 | Hanya komponen mendatar tali itu yang melawan kabel.
keliru: 144 | Yang besarnya 240 N adalah komponen mendatarnya, bukan tegangannya.
bahas: $T\cos 53^\circ = 240$, jadi $T = 240 : 0,6 = 400$ N.
:::

Kalau dua gaya sudah diketahui, gaya mana yang membuatnya setimbang?

:::alat meja-gaya Cincin di meja gaya
Atur besar dan arah gaya hijau sampai cincinnya tepat di titik merah.
misi: satu | Setimbangkan soal 1
misi: dua | Setimbangkan soal 2
misi: tiga | Setimbangkan soal 3
:::

Gaya ketiga selalu **kebalikan dari resultan** dua gaya pertama: sama besar, dan arahnya berbeda 180°.

## Di dunia nyata | Sengaja tidak lurus

:::nyata
### Kabel listrik
ikon: petir
Kabel di antara dua tiang dibiarkan melengkung. [Makin kecil tegangannya](https://jurnal.uisu.ac.id/index.php/jet/article/download/2071/1470), makin besar lengkungannya.
### Tali pengangkat barang
ikon: timbangan
Di [tabel keselamatan OSHA](https://www.osha.gov/laws-regs/regulations/standardnumber/1918/1918AppII), sepasang tali yang miring 30° dari mendatar hanya boleh memikul separuh beban tali tegak.
:::

## Cek | Uji pemahamanmu

:::cek
Lampu 80 N digantung di tengah tali. Kedua sisi talinya miring 30° dari mendatar. Tegangan tiap sisinya …

- [ ] 40 N
- [ ] 46 N
- [ ] 160 N
- [x] 80 N

Petunjuk: Dua komponen tegaknya bersama-sama menahan 80 N.
Pembahasan: $2T\sin 30^\circ = 80$, jadi $T = 80$ N.
:::

:::cek
Cincin ditarik 9 N dengan arah 0° dan 12 N dengan arah 90°. Gaya ketiga yang membuatnya setimbang …

- [ ] 15 N, arah 53°
- [ ] 21 N, arah 225°
- [x] 15 N, arah 233°
- [ ] 3 N, arah 270°

Petunjuk: Cari resultannya, lalu balik arahnya.
Pembahasan: Resultannya 15 N dengan arah 53°. Kebalikannya 15 N dengan arah $53^\circ + 180^\circ = 233^\circ$.
:::

:::cek
Papan ditahan tali A yang bersudut 70° dan tali B yang bersudut 40° terhadap langit-langit. Kedua talinya sama kuat. Kalau bebannya terus ditambah, yang putus lebih dulu …

- [x] tali A
- [ ] tali B
- [ ] keduanya bersamaan
- [ ] tergantung berat papannya

Petunjuk: Komponen mendatar kedua tegangan selalu sama besar.
Pembahasan: $T_A\cos 70^\circ = T_B\cos 40^\circ$. Karena $\cos 70^\circ$ lebih kecil, $T_A$ harus lebih besar.
:::
