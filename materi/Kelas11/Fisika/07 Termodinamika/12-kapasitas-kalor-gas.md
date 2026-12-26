---
judul: Kapasitas Kalor Gas
soal: 13, 15 | | 9
ringkas: Kalornya sama, gasnya sama, tetapi suhunya tidak sama. Temukan sendiri perbandingan 5 : 3 di balik dua silinder.
pola: sains
sampul: gambar/dua-silinder.webp
skrip: termo
---
## Masalah | Dua silinder, dua tungku

![Dua silinder gas di atas dua tungku yang sama. Torak kiri dikunci rangka merah, torak kanan bebas. Kedua termometernya sama tinggi](gambar/dua-silinder.webp)

Isi dan suhu awal kedua silinder ini sama. Tungkunya juga sama besar. Bedanya, torak kiri dikunci.

:::tanya
Kalornya sama. Apakah suhunya naik sama tinggi?
:::

## Tebak dulu | Mana yang lebih panas?

:::tebak lebih-panas
Setelah menerima kalor yang sama, gas di silinder mana yang lebih panas?
- * yang toraknya dikunci
- yang toraknya bebas
- sama panasnya
terbukti: Di sana tidak ada usaha, jadi semua kalor menjadi energi dalam.
meleset: Yang toraknya dikunci. Di sana tidak ada usaha, jadi semua kalor menjadi energi dalam.
:::

## Simulasi | Cari perbandingannya

:::alat dua-tabung Dikunci dan bebas
Atur kalor untuk setiap silinder. Isinya masing-masing 1 mol gas.
misi: kalor | Beri keduanya kalor yang sama, lalu bandingkan suhunya
misi: suhu | Samakan suhu heliumnya, lalu catat kedua kalornya
misi: nitro | Samakan juga suhunya untuk nitrogen
:::

## Konsep dan contoh | Kalor untuk 1 mol dan 1 K

:::svg gambar/kotak-kapasitas.svg
Satu kotak bernilai $\frac{1}{2}R$. Kotak ungu untuk energi dalam. Dua kotak biru untuk usaha, karena gasnya mengembang.
:::

:::rumus Kapasitas kalor molar
Volume tetap:
$$Q_V = nC_V \, \Delta T$$
Tekanan tetap:
$$Q_p = nC_p \, \Delta T$$
Hubungan keduanya:
$$C_p = C_V + R$$
Perbandingannya adalah $\gamma$ dari proses adiabatik:
$$\gamma = \frac{C_p}{C_V}$$
:::

| Gas | $C_V$ | $C_p$ | $\gamma$ |
|---|---|---|---|
| monoatomik | $\frac{3}{2}R$ | $\frac{5}{2}R$ | $\frac{5}{3}$ |
| diatomik | $\frac{5}{2}R$ | $\frac{7}{2}R$ | $\frac{7}{5}$ |

:::info Catatan buku
Buku halaman 191 menulis $C_V = \frac{3}{2}nR$ untuk gas secara umum. Nilai itu hanya berlaku untuk gas monoatomik. Huruf $n$ muncul karena buku menghitung seluruh gas, bukan per mol.
:::

:::bertahap
### Helium, torak dikunci
Helium 0,5 mol dipanaskan pada volume tetap sampai suhunya naik 40 K. Nilai $C_V$ helium 12,5 J/(mol·K).
1. $Q_V = nC_V \, \Delta T$
2. $Q_V = 0,5 \times 12,5 \times 40$
3. $Q_V = 250$ J, semuanya menjadi energi dalam.
### Helium, torak bebas
Helium yang sama dipanaskan pada tekanan tetap, juga sampai suhunya naik 40 K.
1. $C_p =$ [[20,8]] J/(mol·K), dari $12,5 + 8,3$
2. $Q_p =$ [[416]] J, dari $0,5 \times 20,8 \times 40$
3. Kelebihannya menjadi usaha: $416 - 250 =$ [[166]] J
### Nitrogen pada tekanan tetap
Nitrogen 3 mol dipanaskan pada tekanan tetap. Suhunya naik 20 K. Berapa kalor yang diperlukan? ($R = 8,31$)
jawab: 1745,1
satuan: J
keliru: 1246,5 | Itu untuk volume tetap. Di sini gasnya juga melakukan usaha.
keliru: 747,9 | Molekul nitrogen terdiri dari dua atom.
bahas: Nitrogen diatomik, jadi $C_p = \frac{7}{2}R$. Hasilnya $Q_p = 3 \times \frac{7}{2} \times 8,31 \times 20 = 1.745,1$ J.
:::

## Di dunia nyata | Teori yang cocok dengan alam

:::nyata
### Dicocokkan dengan pengukuran
ikon: papan-cek
Menurut rumus, $C_V$ gas monoatomik 12,5 dan gas diatomik 20,8 J/(mol·K). Hasil ukur di buku halaman 191: argon 12,6 dan nitrogen 20,7.
### Kekeliruan Newton
ikon: gelombang
Newton menghitung kecepatan bunyi dengan menganggap suhu udara tetap. Hasilnya [sekitar 15% terlalu kecil](https://en.wikipedia.org/wiki/Speed_of_sound). Getaran bunyi terlalu cepat untuk bertukar kalor, jadi hitungannya perlu $\gamma$.
:::

## Cek | Uji pemahamanmu

:::cek
Untuk kenaikan suhu yang sama, kalor pada tekanan tetap lebih besar daripada pada volume tetap karena …

- [ ] gasnya lebih banyak
- [ ] energi dalamnya naik lebih besar
- [x] sebagian kalornya menjadi usaha
- [ ] sebagian kalornya hilang

Petunjuk: Apa yang dilakukan torak bebas saat gas dipanaskan?
Pembahasan: Kenaikan energi dalamnya sama. Tambahan kalornya dipakai gas untuk mendorong torak.
:::

:::cek
Suatu gas punya $C_V = 20,8$ dan $C_p = 29,1$, dalam J/(mol·K). Gas itu mungkin …

- [ ] helium
- [ ] neon
- [ ] argon
- [x] oksigen

Petunjuk: Hitung $\frac{C_V}{R}$.
Pembahasan: $\frac{20,8}{8,31} \approx 2,5 = \frac{5}{2}$, jadi molekulnya diatomik.
:::

:::cek
Satu mol helium dan satu mol nitrogen menerima kalor yang sama pada volume tetap. Hasilnya …

- [ ] suhu nitrogen naik lebih tinggi
- [x] suhu helium naik lebih tinggi
- [ ] kenaikan suhunya sama
- [ ] hanya helium yang suhunya naik

Petunjuk: Gas mana yang tempat penyimpanan energinya lebih sedikit?
Pembahasan: $C_V$ helium lebih kecil, jadi kalor yang sama menaikkan suhunya lebih tinggi.
:::
