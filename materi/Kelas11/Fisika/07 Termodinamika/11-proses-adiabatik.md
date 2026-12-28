---
judul: Proses Adiabatik
soal: 11 | 4, 15 | 16
ringkas: Satu dorongan cepat bisa menyalakan api tanpa korek. Dorong sendiri batangnya, lalu hitung seberapa panas udaranya.
pola: sains
sampul: gambar/gobek-api.webp
skrip: termo
---
## Masalah | Api dari satu dorongan

![Tabung kayu berdiri di meja bambu. Di sampingnya batang gobek yang ujungnya membara dan berasap, dan seonggok serabut kering](gambar/gobek-api.webp "Ilustrasi gobek api, pemantik tradisional dari Nusantara")

Batang kayu ini didorong cepat ke dalam tabung yang tertutup. Saat dicabut, serabut di ujungnya sudah membara. Namanya [gobek api](https://sonobudoyo.jogjaprov.go.id/en/tulisan/read/gobek-api-teknologi-pemantik-api-tradisional-dari-nusantara).

:::tanya
Dari mana panasnya, padahal tidak ada api dan tidak digesek?
:::

## Tebak dulu | Harus cepat

:::tebak dorong-cepat
Kenapa batangnya harus didorong dengan cepat?
- supaya gesekannya besar
- * supaya kalornya tidak sempat keluar
- supaya udaranya keluar dari tabung
terbukti: Usaha tanganmu masuk ke energi dalam udara. Kalau cepat, energi itu tidak sempat lolos lewat dinding.
meleset: Supaya kalornya tidak sempat keluar. Usaha tanganmu masuk ke energi dalam udara, lalu tertahan di sana.
:::

## Simulasi | Nyalakan serabutnya

:::alat gobek Gobek api
Geser batangnya, lalu lihat suhu udara di dalamnya. Bandingkan dorongan cepat dan pelan.
misi: nyala | Nyalakan serabutnya
misi: dobel | Buat suhunya sekitar 600 K, dua kali semula
misi: pelan | Tekan sampai 2 mL tanpa menyalakannya
:::

## Konsep dan contoh | Tanpa kalor

:::svg gambar/pantul-torak.svg
Panah hijau adalah kecepatan molekul. Torak yang mendekat memukul molekul seperti raket memukul bola.
:::

:::rumus Proses adiabatik
Tidak ada kalor yang masuk atau keluar: $Q = 0$, jadi
$$\Delta U = -W$$
Suhu dan volumenya mengikuti
$$T_1V_1^{\gamma-1} = T_2V_2^{\gamma-1}$$
Tekanan dan volumenya mengikuti
$$p_1V_1^{\gamma} = p_2V_2^{\gamma}$$
Nilai $\gamma$ (gamma) adalah $\frac{5}{3}$ untuk gas monoatomik dan $\frac{7}{5}$ untuk gas diatomik, termasuk udara.
:::

:::bertahap
### Udara di dalam gobek
Udara 64 mL bersuhu 300 K dimampatkan adiabatik menjadi 2 mL.
1. Untuk udara, $\gamma - 1 = 0,4$.
2. $\frac{T_2}{T_1} = \left(\frac{V_1}{V_2}\right)^{0,4} = 32^{0,4}$
3. $32^{0,4} = (2^5)^{0,4} = 2^2 = 4$, jadi $T_2 = 300 \times 4 = 1.200$ K.
### Helium dimampatkan
Helium ($\gamma = \frac{5}{3}$) bersuhu 250 K dimampatkan adiabatik sampai volumenya seperdelapan.
1. $8^{2/3} = (2^3)^{2/3} = 2^2 =$ [[4]]
2. $T_2 = 250 \times 4 =$ [[1.000|1000]] K
3. $8^{5/3} = 2^5$, jadi tekanannya menjadi [[32]] kali semula.
### Usaha dari simpanan energi
Gas monoatomik 0,4 mol mengembang adiabatik. Suhunya turun dari 450 K menjadi 250 K. Berapa usaha gas? ($R = 8,31$)
jawab: 997,2
satuan: J
keliru: -997,2 | Itu $\Delta U$. Usaha gas berlawanan tandanya.
keliru: 664,8 | Untuk gas monoatomik, $\Delta U = \frac{3}{2} nR \, \Delta T$.
bahas: $nR = 0,4 \times 8,31 = 3,324$ J/K, jadi $\Delta U = \frac{3}{2} \times 3,324 \times (-200) = -997,2$ J. Karena $W = -\Delta U$, usahanya $997,2$ J.
:::

:::info Catatan buku
Buku memakai kata adiabatis. Halaman 190 menyebut pembakaran di mesin mobil sebagai proses adiabatik. Yang mendekati adiabatik adalah saat torak menekan dan saat torak terdorong, karena sangat cepat. Pembakarannya justru memberi gas banyak energi.
:::

## Di dunia nyata | Memanas dan mendingin sendiri

![Gunung dengan awan berbentuk topi di puncaknya, dilihat dari sawah](gambar/awan-gunung.webp "Ilustrasi: awan topi di puncak gunung")

:::nyata
### Topi awan di puncak gunung
ikon: awan-matahari
Udara yang naik di lereng mengembang, jadi suhunya turun [hampir 10 °C setiap 1.000 meter](https://meted.ucar.edu/ams/wim_2014/6b.html). Uap airnya mengembun menjadi awan.
### Mesin diesel tanpa busi
ikon: gir
Caranya sama seperti gobek api. Udara di silindernya dimampatkan sampai sangat panas, lalu [solar yang disemprotkan langsung terbakar](https://www.cummins.com/news/2023/04/18/how-do-diesel-engines-work).
### Pentil ban yang dibuka
ikon: tekanan
Udara menyembur dan mengembang sangat cepat. Energi dalamnya terpakai, jadi semburannya terasa dingin.
:::

## Cek | Uji pemahamanmu

:::cek
Udara yang naik di lereng gunung menjadi lebih dingin karena …

- [ ] kalornya diambil batu gunung
- [x] udaranya mengembang dan memakai energi dalamnya
- [ ] letaknya lebih jauh dari Matahari
- [ ] udaranya dimampatkan oleh lereng

Petunjuk: Tekanan udara di atas lebih rendah.
Pembahasan: Gumpalan udara mengembang dan mendorong udara di sekitarnya. Usahanya diambil dari energi dalam.
:::

:::cek
Gas monoatomik ($\gamma - 1 = \frac{2}{3}$) dimampatkan adiabatik sampai volumenya $\frac{1}{64}$ semula. Suhu mutlaknya menjadi …

- [ ] 4 kali
- [ ] 8 kali
- [x] 16 kali
- [ ] 64 kali

Petunjuk: $64 = 4^3$.
Pembahasan: $64^{2/3} = (4^3)^{2/3} = 4^2 = 16$.
:::

:::cek
Mesin diesel tidak punya busi. Solarnya terbakar karena …

- [x] udaranya sudah sangat panas saat dimampatkan
- [ ] toraknya bergesekan dengan silinder
- [ ] silindernya dipanaskan dari luar
- [ ] solar terbakar di suhu berapa pun

Petunjuk: Ingat gobek api.
Pembahasan: Usaha torak menaikkan energi dalam udara dalam waktu yang sangat singkat.
:::
