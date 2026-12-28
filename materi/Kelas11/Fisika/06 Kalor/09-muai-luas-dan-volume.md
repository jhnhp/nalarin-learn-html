---
judul: Muai Luas dan Volume
soal: 5, 12 | 11, 16 | 11
ringkas: Lubang di logam yang dipanaskan ikut membesar, dan cairan memuai lebih banyak daripada wadahnya.
pola: sains
sampul: gambar/stoples.webp
skrip: kalor
---

## Masalah | Tutup stoples yang macet

![Air panas dari teko dituang ke tutup logam stoples selai yang berdiri di baskom](gambar/stoples.webp)

Tutup logamnya tidak bisa diputar. Setelah disiram air panas, tutup itu terbuka dengan mudah.

:::tanya
Kalau tutupnya memuai, bukankah lubangnya justru menyempit?
:::

## Tebak dulu | Lubang di pelat panas

:::tebak lubang
Pelat logam berlubang dipanaskan merata. Lubangnya …
- mengecil, karena logamnya memuai ke dalam
- tetap, karena lubang tidak memuai
- * membesar, seperti kalau lubang itu berisi logam
terbukti: Bayangkan lubangnya masih terisi logam yang sama. Isinya membesar, dan tepi lubangnya ikut.
meleset: Lubangnya membesar. Bayangkan lubang itu masih terisi logam yang sama: isinya membesar, dan tepinya ikut.
:::

## Simulasi | Bola yang tersangkut

:::alat cincin Loloskan bolanya
Keduanya dari kuningan. Pemuaiannya digambar 30 kali lebih besar.
misi: lolos | Loloskan bolanya dengan memanaskan salah satu benda
misi: sama | Panaskan keduanya sampai sama panas, lalu turunkan bolanya
misi: jepit | Buat bola yang sudah lolos tidak bisa ditarik kembali
:::

## Konsep dan contoh | Dua kali dan tiga kali

:::rumus Muai luas dan volume
$$\Delta A = 2\alpha \, A_0 \, \Delta T$$

$$\Delta V = \gamma \, V_0 \, \Delta T$$

Untuk zat padat, **koefisien muai volume** $\gamma = 3\alpha$. Lubang dan rongga memakai koefisien bahan di sekelilingnya.
:::

:::svg gambar/muai-luas.svg
Panjang dan lebar sama-sama bertambah, jadi tambahannya dua kali. Sudut kecilnya bisa diabaikan.
:::

:::bertahap
### Pelat tembaga
Pelat tembaga berukuran $50 \times 80$ cm ($\alpha = 17 \times 10^{-6}$ per °C) dipanaskan dari 20 °C sampai 70 °C. Berapa tambahan luasnya?
1. $A_0 = 50 \times 80 = 4.000$ cm².
2. $2\alpha = 34 \times 10^{-6}$, jadi $2\alpha \, \Delta T = 0{,}0017$.
3. $\Delta A = 0{,}0017 \times 4.000 = 6{,}8$ cm².
### Lubang di pelat baja
Luas lubang di pelat baja ($\alpha = 12 \times 10^{-6}$ per °C) 250 cm². Pelatnya naik 150 °C. Berapa luas lubangnya sekarang?
1. $\Delta A = 2 \times 12 \times 10^{-6} \times 250 \times 150 =$ [[0,9]] cm².
2. Lubangnya **membesar** menjadi $250 + 0{,}9 =$ [[250,9]] cm².
### Balok aluminium
Balok aluminium 500 cm³ ($\alpha = 24 \times 10^{-6}$ per °C) dipanaskan dari 25 °C sampai 125 °C. Berapa tambahan volumenya?
jawab: 3,6
satuan: cm³
keliru: 1,2 | Untuk volume, pakai $\gamma = 3\alpha$.
keliru: 2,4 | Itu untuk luas. Untuk volume, pakai $\gamma = 3\alpha$.
keliru: 4,5 | Pakai perubahan suhunya, 100 °C.
bahas: $\gamma = 3\alpha = 72 \times 10^{-6}$, jadi $\Delta V = 72 \times 10^{-6} \times 50.000 = 3{,}6$ cm³.
:::

Cairan memuai jauh lebih banyak daripada zat padat. Coba isi tangki ini sampai penuh.

:::alat tumpah Tangki dijemur
Tangki ini muat 10 liter pada 20 °C, lalu dijemur.
misi: banyak | Tumpahkan lebih dari 400 mL cairan
misi: bahan | Cari bahan tangki yang paling sedikit menumpahkan bensin di 60 °C
misi: aman | Isi bensinnya sepenuh mungkin tanpa tumpah di 60 °C
:::

Tangkinya ikut memuai, jadi yang tumpah hanya selisihnya:

$$V_{\text{tumpah}} = (\gamma_{\text{cairan}} - 3\alpha_{\text{wadah}}) \, V_0 \, \Delta T$$

:::contoh Drum di bawah terik matahari
Drum baja 200 L ($\alpha = 12 \times 10^{-6}$ per °C) diisi penuh bensin ($\gamma = 950 \times 10^{-6}$ per °C) pada 20 °C, lalu memanas sampai 40 °C. Berapa liter yang tumpah?
1. Selisih koefisien: $950 - 3 \times 12 = 914$, dikali $10^{-6}$ per °C.
2. $V_0 \, \Delta T = 200 \times 20 = 4.000$.
3. $914 \times 10^{-6} \times 4.000 \approx 3{,}66$ L yang tumpah.
Jawaban: Sekitar 3,7 liter.
:::

:::info Catatan buku
Tabel 6.3 di buku (halaman 164) memuat koefisien muai **volume** untuk cairan dan gas. Angka alkohol, benzena, aseton, dan udaranya 10 kali terlalu kecil: [alkohol](https://openstax.org/books/university-physics-volume-2/pages/1-3-thermal-expansion) seharusnya sekitar $1{,}1 \times 10^{-3}$ per °C.
:::

## Di dunia nyata | Sisakan ruang

:::nyata
### Tangki bensin
ikon: tabung
Tangki tidak diisi sampai ke lehernya, supaya ada ruang saat bensinnya memuai.
### Roda kereta
ikon: gir
Pelek baja dipanaskan, dipasang di roda, lalu mendingin dan mencengkeram kuat tanpa baut.
:::

## Cek | Uji pemahamanmu

:::cek
Tutup logam stoples disiram air panas. Tutupnya mudah dibuka karena …

- [x] lubang tutupnya membesar lebih banyak daripada leher kacanya
- [ ] kacanya menyusut saat dipanaskan
- [ ] logamnya menjadi lunak
- [ ] udara di dalam stoples keluar

Petunjuk: Bandingkan koefisien muai logam dan kaca.
Pembahasan: Logam memuai lebih banyak daripada kaca, dan lubangnya ikut membesar. Jepitannya jadi longgar.
:::

:::cek
Botol kaca berisi penuh air dan botol aluminium berisi penuh air dipanaskan 30 °C. Air di botol **aluminium** tumpah lebih sedikit, sebab …

- [ ] air memuai lebih sedikit di dalam logam
- [ ] kalor jenis aluminium lebih kecil
- [x] botol aluminiumnya membesar lebih banyak
- [ ] botol kacanya mengecil

Petunjuk: Yang tumpah adalah selisih tambahan volume air dan tambahan volume botolnya.
Pembahasan: Airnya memuai sama banyak. Rongga botol aluminium membesar lebih banyak daripada rongga botol kaca, jadi yang tumpah lebih sedikit.
:::

:::cek
Kubus logam 1.000 cm³ dipanaskan. Setiap rusuknya bertambah 0,1%. Volumenya bertambah kira-kira …

- [ ] 0,1 cm³
- [ ] 1 cm³
- [ ] 2 cm³
- [x] 3 cm³

Petunjuk: Ada tiga arah: panjang, lebar, dan tinggi.
Pembahasan: Ketiga arahnya bertambah 0,1%, jadi volumenya bertambah kira-kira 0,3%, yaitu 3 cm³. Itulah asal angka 3 di $\gamma = 3\alpha$.
:::
