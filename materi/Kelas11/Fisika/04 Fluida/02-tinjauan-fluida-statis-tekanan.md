---
judul: Tekanan di Dalam Zat Cair
soal: 2, 7 | 1, 7 | 1
ringkas: Makin dalam menyelam, makin besar tekanannya. Lebar lautnya tidak berpengaruh.
pola: sains
sampul: gambar/penyelam.webp
skrip: statis
---

## Masalah | Menyelam 70 meter

![Penyelam berkacamata kayu meluncur turun ke terumbu karang berwarna-warni](gambar/penyelam.webp)

Penyelam Suku Bajau bisa turun sampai [70 m](https://www.joh.cam.ac.uk/node/6318) hanya dengan pemberat dan kacamata kayu. Di sana, air menekan telapak tangannya dengan gaya seberat mobil kecil.

:::tanya
Mengapa tangannya tidak remuk?
:::

## Tebak dulu | Kolam atau danau

:::tebak kolam
Kamu menyelam 3 m di kolam renang, lalu 3 m di danau yang sangat luas. Tekanan air di telingamu …
- lebih besar di danau
- lebih besar di kolam
- * sama besar
terbukti: Yang menentukan hanya kedalamannya, bukan banyaknya air di sekelilingmu.
meleset: Sama besar. Yang menentukan hanya kedalamannya, bukan banyaknya air di sekelilingmu.
:::

## Simulasi | Turun pelan-pelan

:::alat menyelam Menyelam
Perhatikan panjang panahnya, dan batang tekanan di kanan.
misi: tiga | Di air tawar, cari kedalaman saat tekanan totalnya 3 atm
misi: buih | Lepaskan gelembung dari kedalaman 30 m atau lebih, dan ikuti sampai ke permukaan
misi: garam | Bandingkan air tawar dan Laut Mati di kedalaman 40 m
:::

Panahnya datang dari segala arah dan sama besar. Tekanan di telapak dan di punggung tangan saling mengimbangi, jadi tangannya tidak remuk.

## Konsep dan contoh | Berat air di atasmu

:::svg gambar/kolom-air.svg
Luas $A$ tercoret, jadi lebar kolomnya tidak berpengaruh.
:::

:::rumus Tekanan hidrostatis dan tekanan total
$$p_h = \rho g h$$

$$p = p_0 + \rho g h$$

$\rho$ massa jenis zat cairnya, $h$ kedalaman yang diukur **dari permukaan**, dan $p_0$ tekanan udara di atasnya. Di permukaan laut, $p_0$ kira-kira $10^5$ Pa atau 1 atm.
:::

:::contoh Penyelam di 70 meter
Massa jenis air laut 1.030 kg/m³. Berapa tekanan total di kedalaman 70 m?

1. Tekanan airnya $1.030 \times 10 \times 70 = 721.000$ Pa.
2. Tambahkan tekanan udaranya: $100.000 + 721.000 = 821.000$ Pa.

Jawaban: 821.000 Pa, atau lebih dari 8&nbsp;kali tekanan udara
:::

:::svg gambar/teko.svg
Bentuk wadah juga tidak berpengaruh. Ini disebut **paradoks hidrostatis**. Air di badan teko dan di cereknya selalu sama tinggi.
:::

:::bertahap
### Dasar akuarium
Akuarium berisi air tawar setinggi 45 cm. Berapa tekanan hidrostatis di dasarnya?
1. Ubah satuannya: 45 cm adalah $0,45$ m.
2. $p_h = 1.000 \times 10 \times 0,45 = 4.500$ Pa.
### Kolam loncat indah
Dalamnya 5 m. Berapa tekanan total di dasarnya kalau $p_0 = 100.000$ Pa?
1. Tekanan airnya $1.000 \times 10 \times 5 =$ [[50.000]] Pa.
2. Tekanan totalnya $100.000 + 50.000 =$ [[150.000]] Pa.
### Mencari kedalaman
Alat ukur di dasar danau menunjukkan tekanan total 340.000 Pa. Berapa meter dalamnya?
jawab: 24
satuan: m
keliru: 34 | Tekanan totalnya masih memuat tekanan udara. Kurangi dulu.
keliru: 44 | Tekanan udaranya dikurangkan, bukan ditambahkan.
bahas: Tekanan airnya $340.000 - 100.000 = 240.000$ Pa, jadi $h = \frac{240.000}{1.000 \times 10} = 24$ m.
:::

:::info Catatan buku
Buku halaman 94 menyebut $p_0 + \rho g h$ sebagai tekanan hidrostatis. Di sini tekanan hidrostatis hanya $\rho g h$. Kalau tekanan udara ikut dihitung, namanya tekanan total atau tekanan mutlak.
:::

## Di dunia nyata | Tebal di bawah

:::nyata
### Bendungan
ikon: tekanan
Bendungan Hoover di Amerika Serikat setebal [201 m di dasar, tetapi hanya 14 m di puncaknya](https://www.asce.org/about-civil-engineering/history-and-heritage/historic-landmarks/hoover-dam). Makin ke bawah, makin kuat air mendorongnya.
### Kantong infus
ikon: jantung
Kantong infus digantung lebih tinggi daripada lengan. Kalau terlalu rendah, darah menekan lebih kuat dan naik ke selangnya.
### Titik terdalam di laut
ikon: tetes
Palung Mariana dalamnya [10.935 m](https://oceanexplorer.noaa.gov/facts/ocean-depth.html). Tekanan di dasarnya lebih dari 1.100&nbsp;kali tekanan udara di pantai.
:::

## Cek | Uji pemahamanmu

:::cek
Ember berisi air setinggi 30 cm. Ada lubang kecil di dindingnya, 10 cm dari dasar. Tekanan hidrostatis di lubang itu …

- [ ] 1.000 Pa
- [x] 2.000 Pa
- [ ] 3.000 Pa
- [ ] 4.000 Pa

Petunjuk: Kedalaman diukur dari permukaan air, bukan dari dasar.
Pembahasan: Lubangnya $30 - 10 = 20$ cm di bawah permukaan, jadi $1.000 \times 10 \times 0,2 = 2.000$ Pa.
:::

:::cek
Dua tabung diisi setinggi 50 cm. Tabung pertama berisi minyak, tabung kedua berisi air. Tekanan hidrostatis di dasarnya lebih besar di …

- [x] tabung air, karena massa jenis air lebih besar
- [ ] tabung minyak, karena minyak lebih kental
- [ ] tabung yang lebih lebar, apa pun isinya
- [ ] keduanya sama, karena tingginya sama

Petunjuk: Lihat lagi apa saja yang ada di $\rho g h$.
Pembahasan: Nilai $g$ dan $h$ sama, jadi tinggal $\rho$ yang menentukan. Massa jenis air lebih besar daripada minyak. Kekentalan dan lebar tabung tidak ada di rumusnya.
:::

:::cek
Jendela kapal selam mini luasnya $0,2$ m². Di kedalaman 50 m di laut ($\rho = 1.030$ kg/m³), air mendorong jendela itu dengan gaya …

- [ ] 10.300 N
- [ ] 51.500 N
- [x] 103.000 N
- [ ] 515.000 N

Petunjuk: Hitung tekanannya dulu, lalu pakai $F = p \times A$.
Pembahasan: $p_h = 1.030 \times 10 \times 50 = 515.000$ Pa. Gayanya $515.000 \times 0,2 = 103.000$ N, seberat 10 ton lebih.
:::
