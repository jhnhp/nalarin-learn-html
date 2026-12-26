---
judul: Empat Proses Dasar
soal: 10 | 11 | 10, 12
ringkas: Satu gas, empat perlakuan. Jalankan semuanya dari titik yang sama, lalu kenali setiap proses dari bentuk grafiknya.
pola: sains
sampul: gambar/empat-silinder.webp
skrip: termo
---
## Masalah | Satu gas, empat perlakuan

![Empat silinder bertorak di meja. Pertama diberi beban dan dipanaskan, kedua toraknya dikunci rangka merah, ketiga direndam bak air, keempat dibungkus busa](gambar/empat-silinder.webp)

Keempat silinder ini mula-mula berisi gas yang sama. Toraknya lalu diberi beban tetap, dikunci, direndam bak air, atau dibungkus busa.

:::tanya
Silinder mana yang gasnya paling banyak melakukan usaha?
:::

## Tebak dulu | Di dalam bak air

:::tebak bak-air
Gas di dalam bak air mengembang perlahan. Suhunya tetap. Apakah gas itu menerima kalor?
- tidak, karena suhunya tetap
- * ya, dari air di sekelilingnya
- tidak, kalornya justru keluar
terbukti: Gas memakai energinya untuk mendorong torak, dan air segera menggantinya. Karena itulah suhunya tidak turun.
meleset: Ya. Gas memakai energinya untuk mendorong torak, dan air segera menggantinya. Karena itulah suhunya tidak turun.
:::

## Simulasi | Empat jalan dari titik A

:::alat proses Empat jalan dari A
Pilih prosesnya, lalu geser. Luas daerah berwarna adalah usaha gas.
misi: besar | Cari proses yang usahanya paling besar saat volumenya 6 L
misi: dingin | Buat gas mendingin tanpa membuang kalor
misi: semua | Jalankan keempat prosesnya sampai ujung
:::

## Konsep dan contoh | Kenali dari grafiknya

:::svg gambar/empat-grafik.svg
Yang tetap menentukan bentuk grafiknya. Garis putus-putus adalah isotermal: adiabatik selalu lebih curam.
:::

:::rumus Usaha isotermal
$$W = nRT \ln \frac{V_2}{V_1}$$
Karena $nRT = p_1V_1$, bentuk lainnya adalah
$$W = p_1V_1 \ln \frac{V_2}{V_1}$$
Energi dalamnya tetap, jadi $Q = W$.
:::

:::tips Apa itu ln?
ln adalah logaritma dengan bilangan pokok $e \approx 2,718$. Nilainya biasanya diberikan di soal. Sifatnya sama seperti log:
$$\ln 4 = \ln 2^2 = 2 \ln 2$$
$$\ln \tfrac{1}{2} = -\ln 2$$
:::

:::bertahap
### Mengembang isotermal
Gas bertekanan $4 \times 10^5$ Pa mengembang isotermal dari 2 L menjadi 10 L. Diketahui $\ln 5 \approx 1,6$.
1. $p_1V_1 = 4 \times 10^5 \times 2 \times 10^{-3} = 800$ J
2. $W = 800 \times \ln \frac{10}{2} = 800 \times \ln 5$
3. $W \approx 800 \times 1,6 = 1.280$ J. Kalor yang masuk juga 1.280 J.
### Ditekan isotermal
Gas bertekanan $1 \times 10^5$ Pa ditekan isotermal dari 6 L menjadi 3 L. Diketahui $\ln 2 \approx 0,7$.
1. $p_1V_1 =$ [[600]] J
2. $\ln \frac{3}{6} = -\ln 2 \approx$ [[-0,7|−0,7]]
3. $W \approx$ [[-420|−420]] J. Kalornya juga negatif: keluar dari gas.
### Volume empat kali
Gas bertekanan $5 \times 10^5$ Pa mengembang isotermal dari 1 L menjadi 4 L. Diketahui $\ln 2 \approx 0,7$. Berapa kalor yang masuk?
jawab: 700
satuan: J
keliru: 350 | $\ln 4$ dua kali $\ln 2$.
keliru: 1500 | Itu rumus tekanan tetap. Di sini tekanannya turun.
keliru: 0 | Suhu tetap bukan berarti tanpa kalor.
bahas: $p_1V_1 = 500$ J dan $\ln 4 = 2 \ln 2 \approx 1,4$. Jadi $Q = W \approx 500 \times 1,4 = 700$ J.
:::

:::jebakan
### Isotermal bukan adiabatik
salah: Suhunya tetap, jadi tidak ada kalor yang masuk atau keluar.
benar: Suhu tetap berarti $\Delta U = 0$. Kalornya sama besar dengan usahanya. Yang tanpa kalor adalah proses adiabatik.
:::

## Di dunia nyata | Proses di sekitarmu

:::nyata
### Panci terbuka: isobarik
ikon: termometer
Uap air mengembang melawan tekanan udara luar yang besarnya tetap.
### Kaleng yang dijemur: isokhorik
ikon: tekanan
Dindingnya kaku. Kalor Matahari hanya menaikkan suhu dan tekanannya. Karena itu kaleng semprot tidak boleh dijemur.
### Gelembung kecil di laut: mendekati isotermal
ikon: gelombang
Gelembung naik perlahan dan membesar. Suhunya terus mengikuti air di sekelilingnya.
:::

## Cek | Uji pemahamanmu

:::cek
Di grafik $p\text{–}V$, proses isokhorik terlihat sebagai garis …

- [ ] mendatar
- [x] tegak
- [ ] lengkung yang turun
- [ ] miring yang naik

Petunjuk: Volume ada di sumbu mendatar, dan nilainya tetap.
Pembahasan: Volumenya tidak berubah, jadi garisnya hanya bisa naik atau turun lurus.
:::

:::cek
Gas ideal mengembang secara isotermal. Pernyataan yang benar …

- [ ] tidak ada kalor yang masuk
- [ ] energi dalamnya berkurang
- [ ] usaha gasnya nol
- [x] semua kalor yang masuk menjadi usaha

Petunjuk: Mulai dari $\Delta U = 0$.
Pembahasan: $\Delta U = Q - W = 0$, jadi $Q = W$.
:::

:::cek
Dari keadaan awal yang sama, gas mengembang sampai volume yang sama. Urutan usahanya dari yang terbesar …

- [x] isobarik, isotermal, adiabatik
- [ ] adiabatik, isotermal, isobarik
- [ ] isotermal, isobarik, adiabatik
- [ ] ketiganya sama besar

Petunjuk: Bandingkan luas di bawah kurvanya di simulasi.
Pembahasan: Tekanan isobarik tetap tinggi, isotermal turun, dan adiabatik turun paling curam. Luasnya mengecil dengan urutan itu.
:::
