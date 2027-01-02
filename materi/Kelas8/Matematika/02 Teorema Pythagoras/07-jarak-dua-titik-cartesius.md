---
judul: Jarak Dua Titik
soal: 9, 17, 18
ringkas: Dua titik di peta selalu bisa menjadi ujung sisi miring. Jaraknya tinggal dihitung.
pola: matematika
sampul: gambar/buka-peta.webp
skrip: segitiga
---
## Teka-teki | Lurus atau lewat jalan?

![Maket kota berpetak dengan pin biru dan pin merah yang dihubungkan garis lurus](gambar/buka-peta.webp)

Pin merah berada 6 petak ke timur dan 3 petak ke utara dari pin biru. Lewat jalan, jaraknya 9 petak.

:::tebak lurus
Kalau burung terbang lurus, kira-kira berapa petak jaraknya?
- 4,5 petak
- * 6,7 petak
- 9 petak
terbukti: Garis lurusnya adalah sisi miring. $\sqrt{6^2 + 3^2} = \sqrt{45}$, sekitar 6,7 petak.
meleset: Jaraknya lebih dari 6 karena masih harus ke utara, tetapi kurang dari 9. $\sqrt{6^2 + 3^2}$ sekitar 6,7 petak.
:::

## Cari polanya | Geser kedua titiknya

:::sim sim/jarak-titik.html 640 Jarak dua titik
Geser kedua titik. Perhatikan segitiga siku-siku yang terbentuk, juga saat koordinatnya negatif.
:::

## Kenapa begitu | Selisih menjadi sisi segitiga

:::svg gambar/segitiga-koordinat.svg
Sisi mendatar adalah selisih $x$. Sisi tegak adalah selisih $y$.
:::

Sumbu $x$ dan sumbu $y$ saling tegak lurus. Karena itu segitiganya pasti siku-siku.

## Rumus dan syaratnya | Rumus jarak

:::rumus Jarak titik A dan B
$$AB = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$$
- $(x_1, y_1)$: koordinat $A$
- $(x_2, y_2)$: koordinat $B$
:::

Titik mana yang disebut pertama tidak berpengaruh. Selisihnya bisa negatif, tetapi kuadratnya sama.

:::info Catatan buku
Di halaman 90, baris pertama penurunan rumusnya tercetak $B^2 = AC^2 + BC^2$. Yang benar $AB^2 = AC^2 + BC^2$.
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Kedua koordinat positif
Berapa jarak $A(2, 1)$ dan $B(14, 10)$?
1. Selisih $x$: $14 - 2 = 12$. Selisih $y$: $10 - 1 = 9$.
2. $AB^2 = 12^2 + 9^2 = 144 + 81 = 225$
3. $AB = 15$ satuan.
### Ada koordinat negatif
gambar: gambar/dua-titik.svg
Berapa jarak $C(-4, 2)$ dan $D(3, -2)$?
1. Selisih $x$: $3 - (-4) =$ [[7]]
2. Selisih $y$: $-2 - 2 =$ [[-4]]
3. $CD^2 =$ [[65]], jadi $CD = \sqrt{65} \approx 8,1$ satuan.
### Giliranmu
Berapa jarak $E(-3, -5)$ dan $F(4, 19)$?
jawab: 25
satuan: satuan
keliru: 31 | Itu jumlah kedua selisihnya. Kuadratkan dulu.
keliru: 14,04 | Periksa selisih $y$: $19 - (-5) = 24$, bukan 14.
keliru: 24,02 | Periksa selisih $x$: $4 - (-3) = 7$, bukan 1.
bahas: Selisihnya 7 dan 24. $\sqrt{49 + 576} = \sqrt{625} = 25$ satuan.
:::

## Jebakan umum | Hati-hati dengan tanda negatif

:::jebakan
### Lupa mengurangi bilangan negatif
salah: Dari $-6$ ke 2, selisihnya 4
benar: Dari $-6$ ke 2, selisihnya $2 - (-6) = 8$
Hitung langkahnya di garis bilangan kalau ragu.
### Menjumlahkan selisih
salah: Selisih 5 dan 5, jadi jaraknya 10
benar: Selisih 5 dan 5, jadi jaraknya $\sqrt{50} \approx 7,1$
Angka 10 adalah jarak lewat jalan, bukan jarak lurus.
:::

## Cek | Uji pemahamanmu

:::cek
Jarak titik $K(-20, 21)$ dari titik asal $O(0, 0)$ adalah …

- [ ] 1 satuan
- [x] 29 satuan
- [ ] 41 satuan
- [ ] $\sqrt{41}$ satuan

Petunjuk: Selisih $x$ dan $y$ dari titik asal adalah koordinatnya sendiri.
Pembahasan: $\sqrt{(-20)^2 + 21^2} = \sqrt{400 + 441} = \sqrt{841} = 29$ satuan.
:::

:::cek
Titik mana yang jaraknya 5 satuan dari $P(1, 1)$?

- [ ] $(6, 6)$
- [ ] $(3, 4)$
- [ ] $(1, 5)$
- [x] $(4, 5)$

Petunjuk: Cari selisih $x$ dan $y$ yang kuadratnya berjumlah 25.
Pembahasan: Dari $(1, 1)$ ke $(4, 5)$, selisihnya 3 dan 4. $\sqrt{9 + 16} = 5$.
:::

:::cek
Titik $K(0, 0)$, $L(4, 2)$, dan $M(3, 4)$ membentuk segitiga. Segitiga itu …

- [ ] siku-siku di $K$
- [ ] siku-siku di $M$
- [x] siku-siku di $L$
- [ ] tidak siku-siku

Petunjuk: Hitung kuadrat ketiga jaraknya, tidak perlu diakarkan.
Pembahasan: $KL^2 = 20$, $LM^2 = 5$, $KM^2 = 25$. Karena $20 + 5 = 25$, sisi miringnya $KM$ dan sudut siku-sikunya di $L$.
:::
