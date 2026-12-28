---
judul: Komponen dan Vektor Satuan
soal: 3 | 3 | 3
ringkas: Satu panah miring bisa diganti dua panah yang saling tegak lurus, seperti gerak pesawat dan gerak bayangannya.
pola: sains
sampul: gambar/lepas-landas.webp
skrip: vektor
---

## Masalah | Bayangan di landasan

![Pesawat aerobatik menanjak di atas landasan, dan bayangannya jatuh tepat di bawahnya](gambar/lepas-landas.webp)

Tengah hari, matahari tepat di atas kepala. Pesawat ini melaju 60 m/s sambil menanjak 30°.

:::tanya
Apakah bayangannya di landasan melaju secepat pesawatnya?
:::

## Tebak dulu | Laju bayangan

:::tebak laju
Berapa kira-kira laju bayangan itu?
- tetap 60 m/s
- * 52 m/s
- 30 m/s
terbukti: Bayangan hanya mengikuti gerak mendatarnya, $60 \cos 30^\circ \approx 52$ m/s.
meleset: Yang benar 52 m/s. Bayangan hanya mengikuti gerak mendatarnya, $60 \cos 30^\circ \approx 52$ m/s.
:::

## Simulasi | Pesawat dan bayangannya

:::alat bayangan Menanjak lebih curam
Geser sudutnya, lalu terbangkan pesawatnya. Perhatikan panah jingga dan panah hijau.
misi: diam | Buat bayangannya diam di tempat
misi: sama | Buat laju bayangan sama dengan laju naiknya
misi: setengah | Buat bayangannya melaju tepat 30 m/s
:::

## Konsep dan contoh | Satu panah menjadi dua

Panah ungu tadi bisa diganti panah jingga yang mendatar (horizontal) dan panah hijau yang tegak (vertikal). Keduanya disebut **komponen**. Mencarinya disebut **menguraikan** vektor.

:::rumus Komponen vektor
$$A_x = A \cos\theta$$
$$A_y = A \sin\theta$$

$A_x$ sejajar sumbu x, $A_y$ sejajar sumbu y, dan $\theta$ diukur dari sumbu x positif.
:::

Soal kadang memberi sudut dari sumbu y. Ketuk kedua tab, lalu cari yang berubah.

:::sisi
### Dari sumbu x
gambar: gambar/sudut-dari-x.svg
Komponen **di samping** sudut memakai cos, yang **di depan** sudut memakai sin.
### Dari sumbu y
gambar: gambar/sudut-dari-y.svg
Aturannya sama, tetapi sekarang komponen y yang ada di samping sudut.
:::

:::tips Nilai yang sering dipakai
| Sudut | sin | cos |
|:--:|:--:|:--:|
| 30° | 0,5 | 0,87 |
| 37° | 0,6 | 0,8 |
| 45° | 0,71 | 0,71 |
| 53° | 0,8 | 0,6 |
| 60° | 0,87 | 0,5 |
:::

:::definisi Vektor satuan
$\hat{i}$ dan $\hat{j}$ adalah panah sepanjang 1 satuan ke arah sumbu x dan sumbu y. Di buku dan kuis, keduanya sering ditulis tebal: **i** dan **j**.

$$\vec{v} = 5\hat{i} + 3\hat{j}$$
:::

:::svg gambar/langkah-ij.svg
Lima langkah $\hat{i}$, lalu tiga langkah $\hat{j}$. Tanda minus berarti melangkah ke kiri atau ke bawah.
:::

:::bertahap
### Dari besar dan arah ke komponen
Gaya 80 N bekerja dengan arah 30°. Tulis gaya itu dengan $\hat{i}$ dan $\hat{j}$.
1. $F_x = 80 \cos 30^\circ \approx 69,3$ N.
2. $F_y = 80 \sin 30^\circ = 40$ N.
3. Jadi $\vec{F} = 69,3\hat{i} + 40\hat{j}$ N.
### Sudut lebih dari 90°
Bola melaju 24 m/s dengan arah 150°.
1. Nilai $\cos 150^\circ$ negatif, jadi $v_x$ mengarah ke [[kiri]].
2. Besarnya $24 \cos 30^\circ \approx 20,8$ m/s.
3. $v_y = 24 \sin 150^\circ =$ [[12]] m/s ke atas.
### Coba sendiri
Gaya 45 N membentuk sudut 37° terhadap **sumbu y**. Berapa besar komponen x-nya?
jawab: 27
satuan: N
keliru: 36 | Itu komponen y. Komponen x ada di depan sudutnya.
bahas: Komponen x di depan sudut, jadi pakai sin: $45 \times 0,6 = 27$ N.
:::

## Di dunia nyata | Dua angka untuk satu arah

:::nyata
### Angin di data cuaca
ikon: awan-matahari
Data cuaca menyimpan angin sebagai [dua komponen](https://mst.nerc.ac.uk/wind_vect_convs.html): u ke arah timur dan v ke arah utara.
### Stik pengendali gim
ikon: target
Stik mengirim [dua angka](https://www.w3.org/TR/2024/WD-gamepad-20240222/) dari −1 sampai 1, satu untuk kiri-kanan dan satu untuk atas-bawah.
:::

## Cek | Uji pemahamanmu

:::cek
Pesawat menanjak makin curam dengan laju tetap. Yang terjadi pada komponen kecepatannya adalah …

- [x] komponen mendatar mengecil, komponen tegak membesar
- [ ] komponen mendatar membesar, komponen tegak mengecil
- [ ] keduanya membesar
- [ ] keduanya tetap, karena lajunya tetap

Petunjuk: Ingat laju bayangan saat sudutnya digeser dari 30° ke 60°.
Pembahasan: Dari 0° ke 90°, nilai $\cos\theta$ mengecil dan nilai $\sin\theta$ membesar.
:::

:::cek
Gaya 100 N membentuk sudut 60° terhadap sumbu y. Besar komponen x-nya …

- [ ] 50 N
- [ ] 100 N
- [x] sekitar 87 N
- [ ] sekitar 173 N

Petunjuk: Komponen x ada di samping atau di depan sudut itu?
Pembahasan: Sudutnya diukur dari sumbu y, jadi komponen x di depannya: $100 \sin 60^\circ \approx 87$ N.
:::

:::cek
Perpindahan $\vec{s} = -3\hat{i} + 8\hat{j}$ m berarti bergeser …

- [ ] 3 m ke kanan dan 8 m ke atas
- [ ] 3 m ke bawah dan 8 m ke kanan
- [ ] 3 m ke kiri dan 8 m ke bawah
- [x] 3 m ke kiri dan 8 m ke atas

Petunjuk: Huruf di belakang angka menunjukkan sumbunya. Tandanya menunjukkan sisinya.
Pembahasan: $-3\hat{i}$ berarti 3 m berlawanan dengan sumbu x positif, dan $8\hat{j}$ berarti 8 m searah sumbu y positif.
:::
