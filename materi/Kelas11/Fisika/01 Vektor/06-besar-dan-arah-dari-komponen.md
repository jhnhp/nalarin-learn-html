---
judul: Besar dan Arah dari Komponen
soal: 14, 19 | 14 | 14
ringkas: Kalkulator bisa mengirim kapal penolong ke arah yang terbalik. Tanda kedua komponennya memberi tahu kapan arahnya harus diperbaiki.
pola: sains
sampul: gambar/nelayan.webp
skrip: vektor
---

## Masalah | Laporan dari laut

![Kapal nelayan biru terapung di laut yang tenang pagi hari, jauh dari daratan](gambar/nelayan.webp)

Mesin kapal ini mati. Nakhodanya melapor: 7 km ke barat dan 24 km ke utara dari pelabuhan. Kalkulator petugas menghitung arahnya: −73,7°.

:::tanya
Kalau kapal penolong mengikuti kalkulator, sampaikah ia ke kapal itu?
:::

## Tebak dulu | Mengikuti kalkulator

:::tebak kalkulator
Arah −73,7° berarti 73,7° di bawah garis ke timur. Kapal penolong akan …
- tiba di kapal itu
- melenceng sedikit
- * menuju arah sebaliknya
terbukti: Kapalnya di barat laut, sedangkan −73,7° menunjuk ke tenggara.
meleset: Ia menuju arah sebaliknya. Kapalnya di barat laut, sedangkan −73,7° menunjuk ke tenggara.
:::

## Simulasi | Selamatkan kapalnya

:::alat kuadran Peta kapal penolong
Taruh kapalnya sesuai laporan, lalu kirim penolong.
misi: tersesat | Kapal di 7 km barat dan 24 km utara, penolong mengikuti kalkulator
misi: selamat | Perbaiki arahnya sampai penolong tiba di kapal yang sama
misi: kembar | Buat kalkulator menjawab 45°, padahal kapalnya di barat daya
:::

## Konsep dan contoh | Dari dua angka ke satu panah

:::rumus Besar dan arah
$$A = \sqrt{A_x^2 + A_y^2}$$
$$\tan\theta = \frac{A_y}{A_x}$$
:::

Kalkulator hanya menerima satu angka, yaitu hasil bagi kedua komponennya. Hasil $24 : (-7)$ dan $(-24) : 7$ sama, padahal arah panahnya berlawanan.

:::svg gambar/empat-kuadran.svg
Kalau x **negatif**, tambahkan 180° ke jawaban kalkulator. Tambahan 360° hanya supaya sudutnya tidak negatif.
:::

:::bertahap
### x negatif
Sebuah robot bergeser $\vec{s} = -8\hat{i} + 6\hat{j}$ m. Tentukan besar dan arahnya.
1. Besarnya $\sqrt{(-8)^2 + 6^2} = \sqrt{100} = 10$ m.
2. Kalkulator menjawab $\tan^{-1}(6 : -8) \approx -37^\circ$.
3. $s_x$ negatif, jadi arahnya $-37^\circ + 180^\circ = 143^\circ$.
### x positif, y negatif
Pesawat bergeser $\vec{r} = 20\hat{i} - 21\hat{j}$ km.
1. Besarnya $\sqrt{400 + 441} =$ [[29]] km.
2. Kalkulator menjawab $-46,4^\circ$. $r_x$ positif, jadi arah itu sudah [[benar]].
3. Dalam 0° sampai 360°, arahnya $-46,4^\circ + 360^\circ =$ [[313,6]]°.
### Coba sendiri
Gaya $\vec{F} = -5\hat{i} - 5\hat{j}$ N. Berapa derajat arahnya dari sumbu x positif?
jawab: 225
satuan: °
keliru: 45 | Itu jawaban kalkulator. Periksa tanda komponen x-nya.
keliru: 135 | Di 135°, komponen y-nya positif.
bahas: Kalkulator menjawab 45°, tetapi $F_x$ negatif. Jadi $45^\circ + 180^\circ = 225^\circ$.
:::

## Di dunia nyata | Komputer juga harus memeriksa

:::nyata
### Fungsi atan2
ikon: chip
Program memakai [atan2](https://mst.nerc.ac.uk/wind_vect_convs.html), yang menerima kedua komponen sekaligus supaya arahnya tidak tertukar.
### Kompas di ponsel
ikon: kompas
Ponsel mengukur medan magnet Bumi [di tiga sumbu](https://developer.android.com/develop/sensors-and-location/sensors/sensors_position), lalu menghitung arah utara dari angka-angka itu.
:::

## Cek | Uji pemahamanmu

:::cek
Untuk $A_x = -1$ dan $A_y = -\sqrt{3}$, kalkulator menjawab 60°. Arah vektornya …

- [ ] 60°
- [x] 240°
- [ ] 120°
- [ ] 300°

Petunjuk: Lihat tanda komponen x-nya.
Pembahasan: Komponen x negatif, jadi $60^\circ + 180^\circ = 240^\circ$. Kedua komponennya negatif, jadi panahnya memang ke kiri bawah.
:::

:::cek
Sebuah truk bergeser 9 km ke timur, lalu 40 km ke selatan. Besar perpindahannya …

- [ ] 49 km
- [ ] 31 km
- [ ] 39 km
- [x] 41 km

Petunjuk: Kedua pergeserannya saling tegak lurus.
Pembahasan: $\sqrt{9^2 + 40^2} = \sqrt{1.681} = 41$ km.
:::

:::cek
Arah vektor mana yang salah kalau langsung mengikuti jawaban kalkulator?

- [ ] $3\hat{i} + 7\hat{j}$
- [ ] $3\hat{i} - 7\hat{j}$
- [x] $-3\hat{i} + 7\hat{j}$
- [ ] ketiganya

Petunjuk: Yang menentukan hanya tanda salah satu komponennya.
Pembahasan: Hanya $-3\hat{i} + 7\hat{j}$ yang komponen x-nya negatif, jadi harus ditambah 180°.
:::
