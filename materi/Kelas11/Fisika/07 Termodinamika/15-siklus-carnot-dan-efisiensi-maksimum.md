---
judul: Siklus Carnot dan Efisiensi Maksimum
soal: | 5, 13, 16 | 13, 17, 18
ringkas: Kalau mesin dibuat sempurna, tanpa gesekan dan tanpa kebocoran, bisakah semua kalornya menjadi usaha?
pola: sains
sampul: gambar/lokomotif-tebu.webp
skrip: termo
---
## Masalah | Lokomotif tebu

![Lokomotif uap hijau menarik lori berisi kayu bakar dan tebu di tepi kebun tebu](gambar/lokomotif-tebu.webp)

Lokomotif uap seperti ini hanya mengubah [sekitar 8% kalor](https://advanced-steam.org/5at/technical-terms/steam-loco-definitions/thermal-efficiency/) bahan bakarnya menjadi usaha.

:::tanya
Kalau mesinnya dibuat sempurna, bisakah efisiensinya 100%?
:::

## Cerita penemuannya | Buku yang hampir hilang

:::cerita
### 1824 · Paris
gambar: gambar/cerita-1824.webp Kincir air yang diputar air dari talang
Sadi Carnot, 28 tahun, bertanya: adakah batas usaha dari kalor? Menurutnya kalor seperti air terjun. Kalor memutar mesin karena "jatuh" dari suhu tinggi ke suhu rendah. Bukunya hampir tidak diperhatikan orang.
### 1832 · Paris
gambar: gambar/cerita-1832.webp Peti kayu berisi gulungan kertas
Carnot meninggal karena kolera pada usia 36 tahun. Karena takut menular, sebagian besar barang dan tulisannya ikut dikubur.
### 1834 · Paris
gambar: gambar/cerita-1834.webp Grafik siklus empat langkah di atas kertas tua
Émile Clapeyron menggambar gagasan Carnot sebagai grafik tekanan terhadap volume. Sejak itu orang mulai memahaminya.
### 1845–1848 · Paris dan Glasgow
gambar: gambar/cerita-1848.webp Seorang pemuda bertanya kepada penjual buku di tepi sungai
William Thomson mencari buku Carnot di toko-toko Paris. Tidak ada yang mengenalnya. Dari tulisan Clapeyron, ia mulai menyusun skala suhu mutlak. Satuannya sekarang memakai gelar Thomson: kelvin.
### Sumber
[MacTutor](https://mathshistory.st-andrews.ac.uk/Biographies/Carnot_Sadi) · [APS News](https://aps.org/apsnews/2009/05/sadi-carnot-heat-engines) · [National Academies](https://www.nationalacademies.org/read/10736/chapter/4) · [Makalah Thomson, 1848](https://web.lemoyne.edu/GIUNTA/kelvin.html).
:::

## Tebak dulu | Mesin yang sempurna

:::tebak mesin-sempurna
Sebuah mesin uap memakai uap 102 °C dan membuang kalor ke udara 27 °C. Tidak ada gesekan dan tidak ada kebocoran. Berapa efisiensi terbesarnya?
- 100%
- sekitar 75%
- * 20%
terbukti: Mesin sempurna pun harus membuang 80% kalornya. Penyebabnya bukan gesekan, tetapi suhunya.
meleset: Hanya 20%. Mesin sempurna pun harus membuang sisanya. Penyebabnya bukan gesekan, tetapi suhunya.
:::

## Simulasi | Mesin terbaik yang mungkin

:::alat carnot Siklus Carnot
Jalankan siklusnya, lalu ubah kedua suhunya.
misi: putar | Jalankan satu siklus penuh
misi: setengah | Buat efisiensinya tepat 50%
misi: banding | Mulai dari 600 K dan 300 K. Mana yang lebih ampuh: tempat panas naik 100 K, atau tempat dingin turun 100 K?
:::

## Konsep dan contoh | Batas dari dua suhu

:::svg gambar/siklus-carnot.svg
Siklus Carnot. Luas daerah di dalam lintasannya adalah usaha setiap siklus.
:::

:::rumus Efisiensi maksimum
Siklus Carnot terdiri atas dua proses isotermal dan dua proses adiabatik, semuanya reversibel. Tidak ada mesin lain yang lebih efisien di antara dua suhu yang sama:
$$\eta_{\text{maks}} = 1 - \frac{T_c}{T_h}$$
Suhunya dalam kelvin. Untuk mesin Carnot:
$$\frac{Q_c}{Q_h} = \frac{T_c}{T_h}$$
:::

:::info Catatan buku
Tabel 7.3 di halaman 200 perlu dibetulkan. Pada langkah pertama, perbandingannya $\ln \frac{V_b}{V_a}$. Langkah ketiga memakai suhu $T_c$ dan $\ln \frac{V_d}{V_c}$. Usaha pada proses adiabatik adalah $W = -nC_V \, \Delta T$.
:::

:::bertahap
### Pembangkit listrik
Uap di sebuah pembangkit bersuhu 477 °C. Kalornya dibuang ke laut bersuhu 27 °C.
1. $T_h = 477 + 273 = 750$ K dan $T_c = 300$ K
2. $\eta_{\text{maks}} = 1 - \frac{300}{750} = 0,6 = 60\%$
3. Pembangkit sungguhan mencapai kira-kira dua pertiganya: $\frac{2}{3} \times 60\% = 40\%$.
### Suhu tempat dingin
Sebuah mesin Carnot punya $T_h = 500$ K dan efisiensi 44%.
1. $\frac{T_c}{T_h} = 1 - 0,44 =$ [[0,56]]
2. $T_c = 0,56 \times 500 =$ [[280]] K
3. Dalam Celsius: $280 - 273 =$ [[7]] °C
### Suhu tempat panas
Sebuah mesin Carnot membuang kalor ke tempat bersuhu 17 °C. Efisiensinya 42%. Berapa suhu tempat panasnya dalam °C?
jawab: 227
satuan: °C
keliru: 500 | Itu dalam kelvin. Ubah ke derajat Celsius.
keliru: 29,3 | Ubah dulu 17 °C ke kelvin.
keliru: 29 | Ubah dulu 17 °C ke kelvin.
bahas: $T_c = 290$ K, jadi $T_h = \frac{290}{1 - 0,42} = 500$ K. Dalam Celsius: $500 - 273 = 227$ °C.
:::

:::jebakan
### Lupa mengubah ke kelvin
salah: Mesin yang bekerja antara 200 °C dan 100 °C bisa mencapai efisiensi 50%.
benar: Suhunya harus dalam kelvin: $1 - \frac{373}{473} \approx 0,21$. Paling besar hanya 21%.
:::

## Di dunia nyata | Mencari dua suhu yang jauh berbeda

:::nyata
### Listrik dari laut dalam
ikon: gelombang
Permukaan laut tropis bisa 27 °C, sedangkan air di kedalaman 900 m [hanya 2–5 °C](https://tethys-engineering.pnnl.gov/sites/default/files/publications/oes-white-paper-on-otec.pdf). Perbedaan suhu ini bisa menjalankan mesin, tetapi efisiensi maksimumnya cuma sekitar 7%.
### Mengapa tidak pernah 100%
ikon: termometer
Efisiensi 100% memerlukan tempat dingin bersuhu 0 K, dan suhu itu tidak pernah tercapai. Karena itu pembangkit listrik memakai uap sepanas yang masih tahan ditanggung logamnya.
:::

## Cek | Uji pemahamanmu

:::cek
Pada langkah adiabatik siklus Carnot, gasnya dibungkus rapat supaya …

- [x] suhunya berubah tanpa bertukar kalor
- [ ] suhunya tetap selama mengembang
- [ ] kalornya masuk lebih cepat
- [ ] tekanannya tidak berubah

Petunjuk: Ingat arti adiabatik.
Pembahasan: Tanpa pertukaran kalor, gas yang mengembang mendingin dan gas yang ditekan memanas. Begitulah gas berpindah dari $T_h$ ke $T_c$ dan kembali lagi.
:::

:::cek
Pasangan suhu mana yang memberi efisiensi maksimum paling besar?

- [ ] 1.000 K dan 700 K
- [x] 400 K dan 200 K
- [ ] 800 K dan 600 K
- [ ] 500 K dan 400 K

Petunjuk: Bandingkan $\frac{T_c}{T_h}$, bukan selisihnya.
Pembahasan: $1 - \frac{200}{400} = 50\%$. Pasangan 1.000 K dan 700 K selisihnya lebih besar, tetapi hanya memberi 30%.
:::

:::cek
Seseorang mengaku membuat mesin berefisiensi 70% yang bekerja di antara 600 K dan 300 K. Pengakuan itu …

- [x] mustahil, karena paling besar 50%
- [ ] mungkin, asalkan tanpa gesekan
- [ ] mungkin, asalkan bahan bakarnya bagus
- [ ] mungkin, asalkan mesinnya sangat besar

Petunjuk: Hitung efisiensi Carnot untuk kedua suhu itu.
Pembahasan: $1 - \frac{300}{600} = 50\%$. Tidak ada mesin yang bisa melewati batas itu, sebagus apa pun buatannya.
:::
