---
judul: Gema, Gaung, dan Sonar
soal: 4, 9, 10, 20
ringkas: Kapal mengukur dalamnya laut tanpa menyentuh dasarnya. Kirim bunyinya dan hitung sendiri.
pola: sains
sampul: gambar/sonar.webp
skrip: gelombang
---
## Masalah | Mengukur laut tanpa menyelam

![Kapal di atas laut yang dibelah, dasar lautnya jauh di bawah](gambar/sonar.webp)

Titik terdalam Palung Jawa berada [7.187 m](https://www.bgs.ac.uk/?p=72154) di bawah permukaan laut. Tidak ada orang yang turun ke sana untuk mengukurnya dengan tali.

:::tanya
Bagaimana sebuah kapal bisa tahu dalamnya?
:::

## Tebak dulu | Pantulan setelah 4 detik

:::tebak pantulan
Kapal mengirim bunyi ke bawah. Pantulannya terdengar 4 s kemudian. Bunyi menempuh 1.500 m tiap detik di air laut. Berapa dalam lautnya?
- 6.000 m
- * 3.000 m
- 1.500 m
terbukti: Dalam 4 s itu bunyinya turun lalu naik lagi. Perjalanan turunnya hanya 2 s.
meleset: Dalam 4 s itu bunyinya turun lalu naik lagi. Perjalanan turunnya hanya 2 s, jadi dalamnya 3.000 m.
:::

## Simulasi | Petakan dasar laut

:::alat sonar Kapal pengukur laut
Dasar laut di sini rekaan. Kirim bunyi, tunggu pantulannya, lalu hitung dalamnya.
misi: hitung | Hitung kedalaman laut di satu titik
misi: palung | Temukan titik yang paling dalam
misi: peta | Ukur sedikitnya lima titik
:::

## Konsep dan contoh | Bunyi yang kembali

Bunyi memantul kalau mengenai permukaan yang keras. Alat yang mengukur jarak dengan pantulan bunyi disebut **sonar**.

:::rumus Jarak dari pantulan
$$s = \frac{v \times t}{2}$$
Dibagi 2 karena $t$ adalah waktu pergi dan pulang.
:::

:::svg gambar/gema.svg
latar: gambar/tebing.webp
Teriakan kembali setelah 1 s. Dengan cepat rambat 340 m/s, tebingnya sejauh $340 \times 1 : 2 = 170$ m.
:::

| | Gema | Gaung |
|---|---|---|
| Datangnya | setelah bunyi asli selesai | saat bunyi asli belum selesai |
| Terdengarnya | seperti diulang | kata-katanya kabur |
| Tempatnya | tebing, lembah | ruang besar berdinding keras |

Telinga baru mendengar pantulan sebagai bunyi terpisah kalau jedanya [sekitar 0,1 s](https://en.wikipedia.org/wiki/Echo) atau lebih. Karena itu, dinding yang jaraknya kurang dari 17 m tidak menghasilkan gema.

:::contoh Lebar lembah
Pendaki berdiri di tengah lembah, di antara dua tebing. Ia bertepuk tangan, lalu mendengar gema pertama setelah 0,8 s dan gema kedua setelah 1,2 s. Berapa lebar lembah itu? Pakai $v = 340$ m/s.

1. Tebing terdekat: $s_1 = \dfrac{340 \times 0,8}{2} = 136$ m.
2. Tebing seberangnya: $s_2 = \dfrac{340 \times 1,2}{2} = 204$ m.
3. Lebar lembah: $136 + 204 = 340$ m.

Jawaban: 340 m.
:::

## Di dunia nyata | Melihat dengan bunyi

:::nyata
### Memeriksa bayi dalam kandungan
ikon: jantung
Alat USG mengirim ultrasonik berfrekuensi [2 sampai sekitar 15 MHz](https://radiopaedia.org/articles/ultrasound-frequencies?lang=gb) ke dalam tubuh. Pantulan dari setiap lapisan jaringan diubah komputer menjadi gambar.
### Dinding studio yang empuk
ikon: megafon
Studio rekaman melapisi dindingnya dengan busa. Busa menyerap bunyi, sehingga hampir tidak ada gaung yang ikut terekam.
:::

## Cek | Uji pemahamanmu

:::cek
Di aula yang kosong, suara pembicara terdengar kabur. Setelah aula penuh penonton, suaranya menjadi lebih jelas. Sebabnya …

- [ ] penonton membuat udara lebih dingin
- [ ] bunyi merambat lebih cepat di antara penonton
- [ ] penonton memantulkan bunyi ke panggung
- [x] tubuh dan pakaian penonton menyerap bunyi, jadi gaungnya berkurang

Petunjuk: Apa yang membuat suara di aula kosong menjadi kabur?
Pembahasan: Suara yang kabur berasal dari gaung, yaitu pantulan dinding yang bertumpuk dengan suara asli. Tubuh dan pakaian menyerap bunyi, sehingga pantulannya melemah.
:::

:::cek
Perahu nelayan mengirim bunyi ke bawah. Pantulan dari kawanan ikan kembali setelah 0,08 s. Cepat rambat bunyi di air laut 1.500 m/s. Kedalaman ikan itu …

- [ ] 120 m
- [x] 60 m
- [ ] 30 m
- [ ] 18,75 m

Petunjuk: Waktu 0,08 s adalah waktu pergi dan pulang.
Pembahasan: $s = \dfrac{1.500 \times 0,08}{2} = 60$ m. Angka 120 m adalah jarak pergi dan pulangnya.
:::

:::cek
Kamu bertepuk tangan 10 m dari dinding sekolah. Cepat rambat bunyi 340 m/s. Apakah kamu mendengar gema yang terpisah?

- [x] Tidak, karena pantulannya kembali hanya sekitar 0,06 s kemudian
- [ ] Tidak, karena dinding sekolah menyerap semua bunyi
- [ ] Ya, karena pantulannya kembali setelah 0,1 s
- [ ] Ya, karena dinding sekolah keras

Petunjuk: Hitung waktu pergi dan pulangnya, lalu bandingkan dengan 0,1 s.
Pembahasan: Bunyinya menempuh 20 m dalam $\dfrac{20}{340} \approx 0,06$ s. Itu kurang dari 0,1 s, jadi pantulannya menyatu dengan tepukan aslinya.
:::
