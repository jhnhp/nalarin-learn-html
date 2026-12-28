---
judul: Menjumlahkan Vektor dengan Gambar
soal: | | 4
ringkas: Haluan perahu tepat ke dermaga seberang, tetapi perahunya mendarat di tempat lain. Dua anak panah menjelaskan sebabnya.
pola: sains
sampul: gambar/perahu.webp
skrip: vektor
---

## Masalah | Perahu yang tidak sampai

![Perahu kayu menyeberangi sungai; haluannya menghadap dermaga berbendera di seberang, sedangkan arus mengalir ke kanan](gambar/perahu.webp)

Haluan perahu ini tepat menghadap dermaga di seberang. Arus sungainya mengalir ke kanan.

:::tanya
Di mana perahunya akan mendarat?
:::

## Cerita penemuannya | Tiga abad menuju anak panah

:::cerita
### 1586 · Belanda
gambar: gambar/baji-1586.webp Rantai empat belas bola melingkari baji kayu; empat bola di lereng landai, dua di lereng curam
Simon Stevin membayangkan rantai bola di atas baji. Empat bola di lereng landai seimbang dengan dua bola di lereng curam, jadi arah ikut menentukan pengaruh gaya.
### 1687 · Inggris
gambar: gambar/buku-1687.webp Buku tua yang terbuka pada gambar jajargenjang, di samping pena bulu dan lilin
Isaac Newton menulis bahwa dua gaya yang bekerja bersama membawa benda menyusuri diagonal jajargenjang.
### 1843 · Irlandia
gambar: gambar/jembatan-1843.webp Seseorang bertopi tinggi menggores rumus di dinding batu sebuah jembatan
William Rowan Hamilton menggores rumus bilangan barunya di batu jembatan. Tiga tahun kemudian ia memakai kata *vektor* dan *skalar*.
### 1881 · Amerika Serikat
gambar: gambar/papan-1881.webp Papan tulis dengan tiga sumbu dan anak panah, serta setumpuk buku tipis di meja
Josiah Willard Gibbs mencetak catatan *Vector Analysis* untuk kelasnya di Yale. Cara menulis vektor sekarang mengikuti catatan itu.
### Sumber
[Linda Hall Library](https://www.lindahall.org/about/news/scientist-of-the-day/simon-stevin/), [UNC](https://philosophy.unc.edu/wp-content/uploads/sites/122/2013/10/tale-of-two-vectors-published.pdf), [Trinity College Dublin](https://www.maths.tcd.ie/pub/HistMath/People/Hamilton/Letters/BroomeBridge.html), [MacTutor](https://mathshistory.st-andrews.ac.uk/Miller/mathword/v/), dan [Smithsonian](https://library.si.edu/es/digital-library/book/elementsvectora00gibb).
:::

## Tebak dulu | Arus yang lebih deras

:::tebak arus
Haluannya tetap tegak lurus ke seberang, tetapi arusnya dua kali lebih deras. Waktu menyeberangnya …
- lebih lama
- lebih singkat
- * tetap sama
terbukti: Arus hanya menggeser perahu ke hilir, bukan ke seberang.
meleset: Tetap sama. Arus hanya menggeser perahu ke hilir, bukan ke seberang.
:::

## Simulasi | Menyeberangi sungai

:::alat sungai Seberangkan perahunya
Sungainya selebar 80 m. Arah haluan 90° berarti tegak lurus ke seberang.
misi: hilir | Haluan 90°, lalu lihat arus menghanyutkan perahu
misi: tepat | Mendarat tepat di dermaga walaupun arusnya paling sedikit 1 m/s
misi: waktu | Bandingkan waktu menyeberang pada dua arus yang berbeda, haluannya tetap 90°
:::

## Konsep dan contoh | Menyambung anak panah

Perahu mengikuti gabungan dua kecepatan. Hasil penjumlahan vektor disebut **resultan** $\vec{R}$. Mencarinya dengan gambar disebut **metode grafis**, dan caranya ada empat.

:::sisi
### Segitiga
gambar: gambar/cara-segitiga.svg
Letakkan pangkal $\vec{B}$ di ujung $\vec{A}$. Resultannya dari pangkal pertama ke ujung terakhir.
### Jajargenjang
gambar: gambar/cara-jajar-genjang.svg
Satukan kedua pangkalnya, lalu buat jajargenjang. Resultannya diagonal dari pangkal itu.
### Poligon
gambar: gambar/cara-poligon.svg
Untuk tiga vektor atau lebih, sambung semuanya ujung ke pangkal.
### Selisih
gambar: gambar/cara-pengurangan.svg
$\vec{A} - \vec{B}$ sama dengan $\vec{A} + (-\vec{B})$. Balik dulu $\vec{B}$, baru disambung.
:::

:::alat urutan Peta harta karun
Empat petunjuk ditulis di kertas yang sobek, jadi urutannya tidak diketahui.
misi: temukan | Jalankan keempat petunjuk sampai harta karunnya ketemu
misi: lain | Temukan lagi dengan urutan yang berbeda
:::

:::bertahap
### Perahu dan arus yang tegak lurus
Perahu menghadap tepat ke seberang dengan kecepatan 2,4 m/s. Arusnya 0,7 m/s. Berapa kecepatannya dilihat dari tepi sungai?
1. Kedua vektor tegak lurus, jadi pakai teorema Pythagoras.
2. $v = \sqrt{2,4^2 + 0,7^2} = \sqrt{6,25}$.
3. $v = 2,5$ m/s, miring ke hilir.
### Seberapa jauh hanyutnya
Sungainya selebar 60 m.
1. Yang membawa perahu ke seberang hanya 2,4 m/s, jadi waktunya $60 : 2,4 =$ [[25]] s.
2. Selama itu arus menggesernya $0,7 \times 25 =$ [[17,5]] m ke hilir.
### Coba sendiri
Lantai berjalan di bandara bergerak 0,8 m/s. Kamu melangkah melintanginya, tegak lurus, dengan 1,5 m/s. Berapa kecepatanmu dilihat dari lantai yang diam?
jawab: 1,7
satuan: m/s
keliru: 2,3 | Angkanya hanya boleh langsung dijumlahkan kalau arahnya sama.
keliru: 0,7 | Pengurangan hanya untuk arah yang berlawanan.
bahas: $v^2 = 1,5^2 + 0,8^2 = 2,89$, jadi $v = 1,7$ m/s.
:::

## Cek | Uji pemahamanmu

:::cek
Pada cara jajargenjang, pangkal kedua vektor …

- [ ] diletakkan berjauhan
- [x] diletakkan di titik yang sama
- [ ] diletakkan di ujung vektor lain
- [ ] tidak perlu diperhatikan

Petunjuk: Bandingkan gambar cara segitiga dan cara jajargenjang.
Pembahasan: Pada cara jajargenjang kedua pangkal disatukan. Yang menyambung ujung ke pangkal adalah cara segitiga.
:::

:::cek
Tiga vektor disambung ujung ke pangkal, dan ujung vektor terakhir tepat kembali ke pangkal vektor pertama. Resultannya …

- [ ] sama dengan vektor pertama
- [ ] sama dengan vektor terakhir
- [ ] jumlah panjang ketiganya
- [x] nol

Petunjuk: Resultan ditarik dari pangkal pertama ke ujung terakhir.
Pembahasan: Pangkal pertama dan ujung terakhirnya di titik yang sama, jadi resultannya nol.
:::

:::cek
Seekor burung terbang 12 m/s ke utara. Angin berembus 5 m/s ke timur. Kecepatan burung dilihat dari tanah …

- [x] 13 m/s, ke arah timur laut
- [ ] 17 m/s, ke arah timur laut
- [ ] 7 m/s, ke arah utara
- [ ] 13 m/s, ke arah barat laut

Petunjuk: Kedua arahnya tegak lurus. Gambar dulu anak panahnya.
Pembahasan: $\sqrt{12^2 + 5^2} = 13$ m/s. Hasilnya di antara utara dan timur.
:::
