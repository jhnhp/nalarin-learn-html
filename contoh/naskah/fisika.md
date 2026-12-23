---
mapel: Fisika
kelas: Kelas 11
bab: 4 Fluida
judul: Tekanan udara dan barometer
ringkas: Kamu hidup di dasar lautan udara. Di sini kamu mengukur beratnya dengan sebuah tabung, lalu menemukan rumusnya dari datamu sendiri.
pola: sains
sampul: aset/gambar/fisika-3.webp
menonjol: Cerita penemuan bergambar, lalu simulasi tabung raksa. Rumusnya dibaca dari data simulasi.
---
## Masalah | Kenapa pompa sumur menyerah di 9 meter?

![Tanah yang dibelah memperlihatkan pompa di permukaan dan sumur yang dalam; air di pipa berhenti jauh sebelum sampai ke pompa](aset/gambar/fisika-sumur.webp "Ilustrasi. Airnya berhenti di sekitar 10 meter, walaupun pompanya masih menyala.")

Di brosur pompa sumur dangkal tertulis [daya isap paling dalam 9 meter](https://www.panasonic.com/content/dam/pim/id/id/GN/GN-130/GN-130H/Waterpump_pdf_Catalogue.pdf). Mesinnya boleh dibuat dua kali lebih kuat, batas itu hampir tidak bergeser. Untuk sumur yang lebih dalam, orang harus memakai pompa jenis lain.

:::tanya
Kalau pompanya masih kuat, apa yang sebenarnya menghentikan airnya?
:::

## Cerita penemuannya | Dari sumur di Italia ke puncak gunung

:::cerita
### 1630-an · Italia
gambar: aset/gambar/fisika-1.webp Pompa tangan kayu di atas sumur batu
Pompa isap hanya sanggup mengangkat air sekitar 10 meter. Galileo menulis tentang keanehan ini, tetapi belum menemukan sebabnya.
### Sekitar 1640 · Roma
gambar: aset/gambar/fisika-2.webp Tabung timah tinggi berdiri di dinding rumah, bagian bawahnya di dalam bak air
Gasparo Berti menegakkan tabung setinggi lebih dari 10 meter berisi air. Saat bawahnya dibuka, airnya turun sedikit lalu berhenti sendiri.
### 1644 · Firenze
gambar: aset/gambar/fisika-3.webp Tabung kaca berisi raksa berdiri terbalik di mangkuk raksa di atas meja kayu
Evangelista Torricelli mengganti air dengan raksa, yang 13,6 kali lebih berat. Tabung 1 meter pun cukup: raksanya berhenti di sekitar 76 cm.
### 19 September 1648 · Puy de Dôme, Prancis
gambar: aset/gambar/fisika-4.webp Gunung dengan satu tabung raksa di puncak dan satu di kakinya
Florin Périer membawa tabung itu ke puncak gunung. Raksanya turun sekitar 8 cm, sedangkan tabung pembanding di kaki gunung tetap.
### Sumber
Sumber: [APS](https://www.aps.org/apsnews/2012/10/torricelli-demonstrates-existence-vacuum), [Chemistry World](https://www.chemistryworld.com/opinion/torricellis-barometer/1017293.article), [Museo Galileo](https://catalogue.museogalileo.it/multimedia/TorricellisBarometricExperimentBis.html), [Linda Hall Library](https://www.lindahall.org/about/news/scientist-of-the-day/florin-perier).
:::

Torricelli membalik cara berpikirnya. Raksa tidak ditarik dari atas, tetapi **didorong dari bawah** oleh udara yang menekan permukaan mangkuk.

## Tebak dulu | Kalau tabungnya dimiringkan, raksanya bagaimana?

:::tebak miring
Tabung raksa berdiri tegak dan raksanya setinggi 76 cm. Tabungnya lalu dimiringkan. Apa yang terjadi pada tinggi raksa, diukur **tegak** dari permukaan mangkuk?
- Bertambah, karena raksanya mengisi lebih banyak tabung
- * Tetap 76 cm
- Berkurang, karena tabungnya jadi lebih rendah
terbukti: Raksa memang mengisi tabung lebih panjang, tetapi tinggi tegaknya tetap. Yang menahannya tekanan udara, dan tekanan udara tidak berubah karena tabungnya miring.
meleset: Tinggi tegaknya tetap 76 cm. Raksa mengisi tabung lebih panjang, tetapi yang menahannya masih tekanan udara yang sama.
:::

## Simulasi | Ukur berat udara dengan sebuah tabung

:::lab fisika aset/gambar/sim-fisika.webp Tabung Torricelli
alt: Tampilan simulasi: tabung kaca berisi raksa di atas meja dengan penggaris di sampingnya
Miringkan tabungnya, ganti raksa dengan cairan lain, lalu bawa alatnya naik gunung. Hasil ukurmu masuk ke tabel dengan sendirinya.
misi: miring | Miringkan tabung sampai ruang kosong di atasnya hilang
misi: cair | Ganti raksa dengan air, lalu lihat setinggi apa tabung yang kamu butuhkan
misi: gunung | Bawa tabung raksa setinggi puncak Semeru, 3.676 m
### Hasil
- Dimiringkan ke mana pun, tinggi tegak raksa tetap 76 cm. Mulai kemiringan sekitar 40° dari garis tegak, ruang kosong di atasnya hilang.
- Air baru berhenti di 10,34 m, setinggi gedung tiga lantai.
- Di ketinggian 3.676 m, raksa tinggal sekitar 48 cm karena udara di atasnya lebih sedikit.
:::

## Konsep dan contoh | Semua cairan berhenti di angka yang sama

Ini hasil ukur dari simulasi, di tepi pantai. Kalikan massa jenis dengan tingginya.

| Cairan | Massa jenis (kg/m³) | Tinggi (m) | Hasil kalinya (kg/m²) |
|---|---:|---:|---:|
| Raksa | 13.600 | 0,760 | 10.336 |
| Gliserin | 1.260 | 8,21 | 10.345 |
| Air laut | 1.025 | 10,09 | 10.342 |
| Air | 1.000 | 10,34 | 10.340 |
| Minyak goreng | 920 | 11,24 | 10.341 |

Cairannya berbeda-beda, hasil kalinya selalu sekitar 10.340 kg/m². Itu massa udara yang menumpuk di atas setiap satu meter persegi: lebih dari 10 ton.

:::svg aset/gambar/fisika-titik.svg
Titik A dan B berada di ketinggian yang sama dalam cairan yang diam, jadi tekanannya sama besar.
:::

Di A yang menekan adalah udara, di B yang menekan adalah cairan setinggi $h$. Karena keduanya sama:

:::rumus Tekanan udara dari tinggi cairan
$$P_0 = \rho g h$$
- $P_0$: tekanan udara (Pa)
- $\rho$: massa jenis cairan (kg/m³)
- $g$: percepatan gravitasi, 9,8 (m/s²)
- $h$: tinggi tegak cairan (m)
:::

Luas tabung tidak ada di rumus itu. Tabung gemuk dan tabung kurus berhenti di tinggi yang sama.

:::contoh Pompa di daerah tinggi
Di sebuah desa di ketinggian 2.000 m, tekanan udaranya 79.500 Pa. Secara teori, setinggi apa air bisa naik karena diisap dari permukaan tanah? Gunakan $g = 9,8$ m/s² dan massa jenis air 1.000 kg/m³.
1. Yang mendorong air naik adalah udara yang menekan permukaan air sumur, jadi batasnya tercapai saat $\rho g h = P_0$.
2. Pindahkan ruasnya: $h = \dfrac{P_0}{\rho g} = \dfrac{79.500}{1.000 \times 9,8}$
3. Hasilnya $h \approx 8,1$ m.
Jawaban: Sekitar 8,1 m. Di pantai batasnya 10,3 m, jadi pompa yang sama lebih cepat menyerah di pegunungan.
:::

## Di dunia nyata | Udara yang bekerja untukmu

:::nyata
### Pompa celup mendorong, bukan mengisap
ikon: tetes
Pompa untuk sumur dalam dipasang di bawah air. Karena mendorong air dari bawah, pompa itu tidak dibatasi angka 10 meter.
### Sedotan tidak menarik minumanmu
ikon: gelas
Kamu hanya mengurangi udara di dalam sedotan. Udara di luar gelaslah yang mendorong minumannya naik.
### Ponsel yang tahu kamu naik tangga
ikon: chip
Sebagian ponsel punya barometer sebesar butir beras. Naik satu lantai setinggi 3 m menurunkan tekanan sekitar 36 Pa, dan sensornya bisa merasakannya.
:::

## Cek | Uji pemahamanmu

:::cek
Raksa di sebuah barometer setinggi 76 cm. Tabungnya diganti dengan tabung yang luas penampangnya dua kali lipat. Setinggi apa raksanya sekarang?
- [ ] 38 cm
- [x] 76 cm
- [ ] 152 cm
- [ ] Tidak bisa ditentukan
Petunjuk: Lihat lagi rumusnya. Besaran apa saja yang ada di sana?
Pembahasan: Tinggi cairan hanya bergantung pada tekanan udara, massa jenis, dan gravitasi. Luas tabung tidak berpengaruh.
:::

:::cek
Di permukaan Bulan tidak ada udara. Tabung berisi raksa yang sama ditegakkan di sana. Apa yang terjadi?
- [ ] Raksanya lebih tinggi karena gravitasi Bulan lebih kecil
- [ ] Raksanya tetap 76 cm
- [ ] Raksanya memenuhi seluruh tabung
- [x] Raksanya turun habis ke mangkuk
Petunjuk: Apa yang mendorong raksa naik di Bumi?
Pembahasan: Tanpa udara, $P_0 = 0$, sehingga tidak ada yang menahan raksa di dalam tabung.
:::

:::cek
Di kaki gunung tinggi raksa 76 cm, di puncaknya 57 cm. Di kaki gunung air bisa diisap sampai 10,3 m. Kira-kira berapa batasnya di puncak?
- [ ] 5,7 m
- [x] 7,7 m
- [ ] 10,3 m
- [ ] 13,7 m
Petunjuk: Hitung dulu berapa bagian tekanan udara yang tersisa di puncak.
Pembahasan: Tekanannya tinggal $\dfrac{57}{76} = 0,75$ kali, jadi batasnya juga 0,75 kali: $0,75 \times 10,3 \approx 7,7$ m.
:::
