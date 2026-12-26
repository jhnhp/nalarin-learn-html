---
judul: Suhu dan Kecepatan Molekul
ringkas: Molekul udara di kamarmu melaju lebih cepat daripada bunyi. Bandingkan dua gas, lalu temukan apa yang sebenarnya diukur termometer.
pola: sains
sampul: gambar/parfum.webp
skrip: termo
---
## Masalah | Wangi yang terlambat

![Botol parfum menyemprot. Satu molekul merah berbelok-belok di antara molekul udara yang biru](gambar/parfum.webp)

Temanmu menyemprotkan parfum di depan kelas. Molekulnya melaju sekitar 200 meter per detik, jadi mestinya sampai ke bangkumu dalam sekejap. Nyatanya, wanginya baru tercium beberapa saat kemudian.

:::tanya
Kalau molekulnya secepat itu, kenapa wanginya terlambat?
:::

## Tebak dulu | Dua balon di kamar yang sama

:::tebak gas-tercepat
Satu balon berisi helium. Satu lagi berisi oksigen, yang molekulnya 8 kali lebih berat. Suhu keduanya sama. Molekul mana yang rata-rata lebih cepat?
- * helium
- oksigen
- sama cepat
terbukti: Suhu yang sama berarti energi kinetik rata-rata yang sama. Yang ringan harus lebih cepat supaya energinya sama.
meleset: Helium. Suhu yang sama berarti energi kinetik rata-rata yang sama, jadi yang ringan harus lebih cepat.
:::

## Simulasi | Balapan dua gas

:::alat balap Nitrogen dan gas kedua
Geraknya diperlambat. Energi kinetik satu molekul ditulis dalam $10^{-21}$ J.
misi: energi | Buat energi kinetik helium sama dengan nitrogen
misi: laju | Ganti ke oksigen, lalu buat lajunya sama dengan nitrogen
misi: dobel | Di suhu 200 K, nitrogen melaju 422 m/s. Buat lajunya dua kali itu
:::

## Konsep dan contoh | Yang diukur termometer

Suhu menunjukkan energi kinetik rata-rata molekul. Jenis gasnya tidak berpengaruh.

:::rumus Energi dan laju molekul
$$\overline{E_k} = \frac32 kT$$
$$v_{rms} = \sqrt{\frac{3RT}{M}}$$

- $T$: suhu dalam **kelvin**, yaitu suhu Celsius ditambah 273
- $k$: tetapan Boltzmann, $1,38 \times 10^{-23}$ J/K
- $R$: tetapan gas, 8,31 J/(mol K)
- $M$: massa molar, yaitu massa satu mol gas (kg/mol)
:::

:::svg gambar/sebaran-laju.svg
Ini molekul nitrogen pada dua suhu. Lajunya tidak seragam. Di suhu tinggi, molekul yang sangat cepat jauh lebih banyak.
:::

:::contoh Nitrogen di kamarmu
Massa satu mol nitrogen 0,028 kg. Berapa laju efektif molekulnya pada suhu 27 °C?

1. $T = 27 + 273 = 300$ K
2. $v_{rms} = \sqrt{\frac{3 \times 8,31 \times 300}{0,028}}$
3. $v_{rms} \approx 517$ m/s

Jawaban: Sekitar 517 m/s. Bunyi di udara hanya sekitar 340 m/s.
:::

:::tips Jadi, kenapa wanginya terlambat?
Molekul parfum menabrak molekul udara miliaran kali setiap detik, dan setiap kali arahnya berubah. Lajunya tinggi, tetapi jalannya berliku. Biasanya angin kecil di kelas yang membawanya sampai ke bangkumu.
:::

:::bertahap
### Energi satu molekul
Berapa energi kinetik rata-rata molekul gas pada suhu 127 °C?
1. $T = 127 + 273 = 400$ K
2. $\overline{E_k} = \frac32 \times 1,38 \times 10^{-23} \times 400$
3. $\overline{E_k} = 8,28 \times 10^{-21}$ J, untuk gas apa pun.
### Lajunya jadi berapa kali?
Gas dipanaskan dari 200 K sampai 1.800 K.
1. Suhunya menjadi [[9]] kali semula.
2. Energi kinetiknya ikut menjadi [[9]] kali semula.
3. Lajunya mengikuti akar suhu, jadi menjadi [[3]] kali semula.
### Hati-hati dengan Celsius
Gas dipanaskan dari 27 °C sampai 927 °C. Laju efektif molekulnya menjadi berapa kali semula?
jawab: 2
satuan: kali
keliru: 4 | Itu perbandingan energinya. Laju mengikuti akar suhu.
keliru: 34,3 | Ubah dulu suhunya ke kelvin.
keliru: 5,9 | Ubah dulu suhunya ke kelvin, baru ditarik akarnya.
bahas: 27 °C adalah 300 K, dan 927 °C adalah 1.200 K. Suhunya 4 kali, jadi lajunya $\sqrt4 = 2$ kali.
:::

## Di dunia nyata | Yang paling cepat, pergi duluan

:::nyata
### Cucian kering di bawah 100 °C
ikon: tetes
Di dalam air pun laju molekulnya beragam. Yang paling cepat lepas menjadi uap, walaupun airnya jauh dari mendidih.
### Hidrogen yang bocor ke antariksa
ikon: planet
Hidrogen adalah gas paling ringan, jadi paling cepat. Di atmosfer atas, sebagian lolos dari tarikan Bumi. [Sekitar 3 kg hidrogen hilang setiap detik](https://www.scientificamerican.com/article/how-planets-lose-their-atmospheres/).
:::

## Cek | Uji pemahamanmu

:::cek
Suhu gas naik dari 27 °C menjadi 327 °C. Energi kinetik rata-rata molekulnya menjadi …

- [ ] 12 kali semula
- [ ] 4 kali semula
- [x] 2 kali semula
- [ ] tetap

Petunjuk: Ubah kedua suhu ke kelvin, lalu bandingkan.
Pembahasan: 27 °C adalah 300 K, dan 327 °C adalah 600 K. Suhu mutlaknya 2 kali, jadi energinya juga 2 kali.
:::

:::cek
Metana bermassa 16 g/mol dan belerang dioksida 64 g/mol berada di satu tabung, jadi suhunya sama. Perbandingan laju efektif metana dan belerang dioksida adalah …

- [ ] 1 : 4
- [x] 2 : 1
- [ ] 4 : 1
- [ ] 1 : 1

Petunjuk: Laju sebanding dengan $\frac{1}{\sqrt M}$.
Pembahasan: Belerang dioksida 4 kali lebih berat, jadi metana $\sqrt4 = 2$ kali lebih cepat.
:::

:::cek
Dua ruangan bersuhu sama. Ruangan A berisi udara, ruangan B berisi helium. Pernyataan yang benar adalah …

- [ ] molekul di A dan B rata-rata sama cepat
- [ ] energi kinetik rata-rata molekul di B lebih besar
- [ ] molekul di A rata-rata lebih cepat karena lebih berat
- [x] energi kinetik rata-rata molekul di A dan B sama

Petunjuk: Apa yang ditentukan oleh suhu?
Pembahasan: Suhu menentukan energi kinetik rata-rata, apa pun gasnya. Lajunya berbeda karena massanya berbeda.
:::
