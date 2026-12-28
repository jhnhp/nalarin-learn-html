---
judul: Konveksi
soal: 6, 13 | 4, 18 | 4
ringkas: Air dan udara membawa kalor sambil mengalir. Yang hangat naik, yang dingin turun.
pola: sains
sampul: gambar/spiral.webp
skrip: kalor
---

## Masalah | Berputar tanpa ditiup

![Spiral kertas bergaris tergantung di tiang kayu, tepat di atas lilin yang menyala](gambar/spiral.webp)

Spiral kertas digantung di atas lilin. Tidak ada yang meniup, tetapi spiralnya terus berputar.

:::tanya
Apa yang mendorongnya?
:::

## Tebak dulu | Setetes pewarna

:::tebak pewarna
Bak kaca berisi air dipanaskan di sudut **kiri** bawah. Setetes pewarna diteteskan tepat di atas api. Pewarnanya akan …
- menyebar rata ke segala arah
- * naik di kiri, bergerak ke kanan, lalu turun
- diam di dasar, dan hanya airnya yang panas
terbukti: Air di atas api memuai dan naik. Air dingin dari kanan mengisi tempatnya, jadi seluruh air berputar.
meleset: Pewarnanya naik di kiri, bergerak ke kanan, lalu turun. Air di atas api memuai dan naik, dan air dingin mengisi tempatnya.
:::

## Simulasi | Buat airnya berputar

:::alat arus Air yang mengaduk dirinya sendiri
Butir berwarna ikut mengalir bersama air. Panah menunjukkan arah alirannya.
misi: lawan | Putar airnya berlawanan arah jarum jam dengan api
misi: dua | Buat dua putaran sekaligus
misi: dingin | Putar airnya tanpa api
misi: diam | Panaskan airnya tanpa membuatnya berputar
:::

## Konsep dan contoh | Kalor yang ikut mengalir

:::definisi Konveksi
Perpindahan kalor **bersama aliran fluida**, yaitu zat cair atau gas. Pada konveksi **alami** (alamiah), fluidanya bergerak sendiri: yang hangat memuai, massa jenisnya turun, lalu naik. Pada konveksi **paksa**, fluidanya digerakkan alat, misalnya kipas atau pompa.
:::

:::rumus Laju kalor konveksi
$$H = h A \, \Delta T$$

$h$ **koefisien konveksi** (W/m²·°C), $A$ luas permukaan, dan $\Delta T$ beda suhu permukaan dengan udara atau airnya.
:::

Udara yang tenang punya $h$ [antara 2 dan 25](https://pages.mtu.edu/~fmorriso/cm3120/typical_values_heat_transfer_coefficient.pdf). Kalau ditiup kipas, $h$-nya bisa 10 kali lebih besar.

:::bertahap
### Alas setrika
Alas setrika seluas 0,03 m² bersuhu 180 °C. Udaranya 30 °C, dan koefisien konveksinya 12 W/m²·°C. Berapa laju kalor konveksinya?
1. $\Delta T = 180 - 30 = 150$ °C.
2. $H = 12 \times 0{,}03 \times 150 = 54$ W.
### Atap seng
Atap seng seluas 40 m² bersuhu 50 °C. Udaranya 32 °C, dan koefisien konveksinya 15 W/m²·°C.
1. $\Delta T = 50 - 32 =$ [[18]] °C.
2. $H = 15 \times 40 \times 18 =$ [[10.800|10800]] W.
### Prosesor komputer
Prosesor melepas 60 W lewat sirip seluas 0,02 m² yang bersuhu 70 °C. Udaranya 30 °C. Berapa $h$ yang dibutuhkan?
jawab: 75
satuan: W/m²·°C
keliru: 100 | Pakai beda suhunya, $70 - 30$.
keliru: 48 | Bagi, jangan dikali: $h = \frac{H}{A \, \Delta T}$.
bahas: $h = \frac{60}{0{,}02 \times 40} = 75$, yaitu 75 W/m²·°C. Udara tenang tidak sampai sebesar itu, jadi prosesornya butuh kipas.
:::

Kalor sering masuk lewat dua jalan sekaligus. Hitung satu per satu, lalu jumlahkan.

:::contoh Ruang dingin toko bunga
Kalor masuk lewat pintu kaca ($k = 0{,}8$; 1,5 m²; tebal 6 mm; beda suhu 3 °C) dan dari permukaan dinding ke udara ruangan ($h = 6$; 20 m²; beda suhu 4 °C). Berapa kalor yang harus dibuang pendinginnya tiap detik?
1. Konduksi lewat kaca: $H = 0{,}8 \times 1{,}5 \times \frac{3}{0{,}006} = 600$ W.
2. Konveksi dari dinding: $H = 6 \times 20 \times 4 = 480$ W.
3. Jumlahnya $600 + 480 = 1.080$ W.
Jawaban: 1.080 W.
:::

Pantai juga punya putaran udara. Geser jamnya, lalu lihat ke mana anginnya bertiup.

:::alat pantai Sehari di pantai
Darat lebih cepat panas dan lebih cepat dingin daripada laut. Angka suhunya contoh.
misi: laut | Cari jam saat angin laut paling kencang
misi: tenang | Cari jam saat anginnya tenang
misi: nelayan | Pilih jam terbaik untuk berlayar ke tengah laut dengan perahu layar
:::

## Di dunia nyata | Menumpang udara hangat

:::nyata
### Elang yang melayang
ikon: awan-matahari
Elang bisa naik tinggi tanpa mengepak. Ia menumpang udara hangat yang naik dari tanah yang panas.
### Pembeku di rak atas
ikon: salju
Di banyak kulkas, bagian terdinginnya di atas. Udara dinginnya turun sendiri ke rak di bawahnya.
### Kipas angin
ikon: turbin
Kipas tidak mendinginkan udara. Udara yang bergerak hanya mengambil kalor kulitmu lebih cepat.
:::

## Cek | Uji pemahamanmu

:::cek
Air di panci dipanaskan dari bawah. Seluruh airnya cepat panas karena …

- [ ] air adalah konduktor yang baik
- [x] air panas naik, dan air dingin turun menggantikannya
- [ ] uap air turun ke dasar panci
- [ ] pancinya ikut menghasilkan kalor

Petunjuk: Lihat lagi nilai $k$ air di pelajaran konduksi.
Pembahasan: Air bukan konduktor yang baik. Kalornya menyebar karena airnya sendiri yang berputar, yaitu konveksi alami.
:::

:::cek
Peristiwa yang termasuk konveksi **alami** adalah …

- [ ] pengering rambut meniupkan udara panas
- [ ] kipas mendinginkan mesin laptop
- [x] asap naik dari api unggun
- [ ] air akuarium diputar pompa

Petunjuk: Cari yang bergerak tanpa bantuan alat.
Pembahasan: Udara panas dan asapnya naik sendiri karena massa jenisnya lebih kecil. Tiga peristiwa lain digerakkan alat, jadi termasuk konveksi paksa.
:::

:::cek
Permukaan secangkir teh melepas 9 W lewat konveksi. Saat ditiup, $h$ menjadi 3 kali semula, sedangkan suhunya masih sama. Laju kalornya menjadi …

- [ ] 3 W
- [ ] 9 W
- [ ] 12 W
- [x] 27 W

Petunjuk: $H$ sebanding dengan $h$.
Pembahasan: $H = hA \, \Delta T$. Kalau $h$ menjadi 3 kali, laju kalornya juga 3 kali: $3 \times 9 = 27$ W.
:::
