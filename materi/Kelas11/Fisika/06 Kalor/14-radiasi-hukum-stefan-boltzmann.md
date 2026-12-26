---
judul: Radiasi
soal: 14 | 13, 20 | 5, 13, 19, 20
ringkas: Setiap benda memancarkan kalor, bahkan di ruang hampa. Sedikit lebih panas, pancarannya jauh lebih kuat.
pola: sains
sampul: gambar/api-unggun.webp
skrip: kalor
---

## Masalah | Hangat dari samping

![Dua orang duduk di samping api unggun pada malam hari. Tangan mereka terulur ke arah api dari samping, bukan di atasnya](gambar/api-unggun.webp)

Udara panas dari api naik ke atas. Tanganmu di **samping** api, tetapi tetap terasa hangat.

:::tanya
Kalornya sampai ke tangan lewat apa?
:::

## Tebak dulu | Tiga kali lebih panas

:::tebak tigakali
Suhu mutlak sebuah bola besi dijadikan 3 kali semula. Kalor yang dipancarkannya tiap detik menjadi …
- 3 kali semula
- 12 kali semula
- * 81 kali semula
terbukti: Dayanya mengikuti pangkat empat suhu mutlak: $3 \times 3 \times 3 \times 3 = 81$.
meleset: Jauh lebih besar, yaitu 81 kali. Dayanya mengikuti pangkat empat suhu mutlak: $3 \times 3 \times 3 \times 3$.
:::

## Simulasi | Dua bola di ruang hampa

:::alat pancar Bola B melawan bola A
Bola A tetap: jari-jarinya 2 cm dan emisivitasnya&nbsp;1. Gelombang di sekelilingnya menggambarkan radiasi.
misi: suhu | Jadikan daya B 16 kali daya A dengan mengubah suhunya saja
misi: besar | Jadikan daya B 16 kali daya A dengan mengubah jari-jarinya saja
misi: samar | Buat B lebih panas daripada A, tetapi dayanya tetap sama
:::

## Konsep dan contoh | Daya pancar

:::definisi Radiasi
Perpindahan kalor lewat **gelombang elektromagnetik**. Radiasi tidak butuh zat perantara, jadi bisa melewati ruang hampa.
:::

:::rumus Hukum Stefan–Boltzmann
$$H = e \sigma A T^4$$

$H$ daya pancar (watt), $A$ luas permukaan (m²), dan $T$ suhu dalam **kelvin**. Tetapannya $\sigma = 5{,}67 \times 10^{-8}$, dalam $\mathrm{W/m^2 \cdot K^4}$.
:::

:::svg gambar/emisivitas.svg
**Emisivitas** $e$ nilainya 0 sampai 1. Pemancar yang baik juga penyerap yang baik. Permukaan yang mengilap memantulkan radiasi.
:::

:::bertahap
### Kawat lampu pijar
Kawat lampu pijar bersuhu 2.000 K. Luas permukaannya $2 \times 10^{-4}$ m² dan $e = 0{,}25$. Berapa daya pancarnya?
1. $T^4 = 2.000^4 = 1{,}6 \times 10^{13}$.
2. Kalikan dengan $\sigma$: $1{,}6 \times 10^{13} \times \sigma = 907.200$.
3. $eA = 0{,}25 \times 2 \times 10^{-4} = 5 \times 10^{-5}$.
4. $907.200 \times 5 \times 10^{-5} = 45{,}36$ W.
### Tapal kuda
Tapal kuda bersuhu 27 °C memancarkan 8 W. Di tungku, suhunya menjadi 927 °C.
1. Suhunya naik dari 300 K menjadi [[1.200|1200]] K, yaitu 4 kali.
2. Dayanya $4^4 =$ [[256]] kali semula.
3. $H = 256 \times 8 =$ [[2.048|2048]] W.
### Pintu tungku
Pintu tungku bersuhu 227 °C, luasnya 0,8 m², dan $e = 0{,}6$. Berapa daya pancarnya?
jawab: 1701
satuan: W
keliru: 72 | Ubah suhunya ke kelvin dulu.
keliru: 2835 | Kalikan juga dengan emisivitasnya.
keliru: 2.835 | Kalikan juga dengan emisivitasnya.
bahas: $T = 227 + 273 = 500$ K, dan $500^4 \times \sigma = 3.543{,}75$. Jadi $H = 0{,}6 \times 0{,}8 \times 3.543{,}75 = 1.701$ W.
:::

Kalau intensitas sinarnya sudah diketahui, kalikan dengan luas, lalu dengan bagian yang diserap.

:::contoh Pemanas air di atap
Sinar Matahari 900 W/m² mengenai kolektor surya seluas 4 m². Setengahnya menjadi kalor untuk 100 kg air. Berapa kenaikan suhu airnya setelah 70 menit?
1. Daya yang diserap $900 \times 4 \times 0{,}5 = 1.800$ W.
2. Waktunya 4.200 s, jadi $Q = 1.800 \times 4.200 = 7.560.000$ J.
3. $\Delta T = \frac{7.560.000}{100 \times 4.200} = 18$ °C.
Jawaban: Suhunya naik 18 °C.
:::

:::info Catatan buku
Di halaman 168, $\sigma$ disebut konstanta Boltzmann. Namanya **konstanta Stefan–Boltzmann**. Di halaman 169, yang emisivitasnya mendekati 0 adalah logam mengilap, bukan semua yang putih.
:::

## Di dunia nyata | Pancaran di sekitarmu

:::nyata
### Selimut darurat
ikon: perisai
Lapisan aluminiumnya memantulkan kembali radiasi tubuh pendaki yang kedinginan.
### Kamera inframerah
ikon: radiasi
Tubuhmu selalu memancarkan inframerah. Kameranya bisa melihatmu di ruangan gelap.
### Atap dicat putih
ikon: gedung
Cat putih memantulkan cahaya Matahari, tetapi tetap memancarkan inframerah. Rumahnya lebih sejuk.
:::

## Cek | Uji pemahamanmu

:::cek
Kalor Matahari sampai ke Bumi melewati ruang hampa. Cara berpindahnya adalah …

- [ ] konduksi
- [ ] konveksi alami
- [ ] konveksi paksa
- [x] radiasi

Petunjuk: Mana yang tidak butuh zat perantara?
Pembahasan: Konduksi dan konveksi butuh partikel. Radiasi berupa gelombang elektromagnetik, jadi bisa melewati ruang hampa.
:::

:::cek
Dua kaleng berisi air panas yang sama. Satu dicat hitam kusam, satu lagi mengilap. Setengah jam kemudian …

- [x] air di kaleng hitam lebih dingin
- [ ] air di kaleng mengilap lebih dingin
- [ ] suhunya sama karena airnya sama
- [ ] air di kaleng hitam makin panas

Petunjuk: Mana yang emisivitasnya lebih besar?
Pembahasan: Permukaan hitam kusam lebih kuat memancarkan kalor, jadi airnya lebih cepat dingin.
:::

:::cek
Suhu mutlak sebuah tungku turun menjadi setengahnya. Daya pancarnya menjadi … semula.

- [ ] $\frac{1}{2}$
- [x] $\frac{1}{16}$
- [ ] $\frac{1}{8}$
- [ ] $\frac{1}{4}$

Petunjuk: Pangkatkan empat perbandingan suhunya.
Pembahasan: $H$ sebanding dengan $T^4$, jadi $\left(\frac{1}{2}\right)^4 = \frac{1}{16}$.
:::
