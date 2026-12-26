---
judul: GLBB dan Luas di Bawah Grafik
soal: 5, 15 | 9, 19 | 3, 9
ringkas: Kemiringan grafik kecepatan memberi percepatan, dan luasnya memberi perpindahan. Dari luas itu muncul semua rumus GLBB.
pola: sains
sampul: gambar/mobil-remot.webp
skrip: kinematika
---

## Masalah | Mobil remot maju lalu mundur

![Anak memegang remot di halaman. Mobil mainan merah berada di depannya, dengan jejak roda di belakangnya](gambar/mobil-remot.webp)

Mobil remot maju, melambat, lalu mundur. Kecepatannya turun lurus dan memotong sumbu waktu.

:::svg gambar/remot-vt.svg
Kecepatan mobil remot selama 6 detik.
:::

:::tebak potong-sumbu
Di mana mobil itu tepat di detik ke‑3?
- Kembali di tempat semula
- * Di titik terjauh, tepat sebelum mundur
- Di tengah-tengah, masih melaju maju
terbukti: Sebelum detik ke‑3 kecepatannya positif, jadi mobil terus maju. Sesudahnya negatif, jadi mobil mundur.
meleset: Mobil itu di titik terjauhnya. Sampai detik ke‑3 kecepatannya positif, jadi mobil terus maju.
:::

## Simulasi | Kendalikan kecepatannya

:::alat remot Mobil remot selama 9 detik
Atur kecepatannya di empat saat. Di antaranya, kecepatannya berubah lurus.
misi: pulang | Buat mobil bergerak, lalu tepat kembali ke tempat semula di detik ke‑9
misi: mundur | Buat perpindahannya −9 m tanpa pernah maju
misi: balik | Buat mobil berbalik arah dua kali
:::

## Konsep dan contoh | Kemiringan dan luas

Kalau kecepatannya berubah sama besar di setiap detik, geraknya disebut **gerak lurus berubah beraturan** (GLBB). Percepatannya tetap.

:::svg gambar/pita-ketik.svg
Pewaktu ketik (*ticker timer*) membuat titik di pita kertas setiap selang waktu yang sama.
:::

:::svg gambar/luas-vt.svg
Kemiringan (gradien) garisnya adalah percepatan. Luas yang diarsir adalah perpindahan.
:::

:::rumus GLBB
$$v = v_0 + at$$
$$\Delta x = v_0t + \tfrac12 at^2$$
$$v^2 = v_0^2 + 2a\,\Delta x$$
- $v_0$ dan $v$: kecepatan awal dan akhir (m/s)
- $\Delta x$: perpindahan (m), $a$: percepatan (m/s²)
:::

Rumus kedua adalah luas persegi panjang ditambah luas segitiga di gambar tadi. Rumus ketiga dipakai kalau waktunya tidak diketahui.

:::bertahap
### Bus menambah kecepatan
Kecepatan bus naik dari 8 m/s menjadi 20 m/s dalam 6 s. Berapa percepatan dan perpindahannya?
1. $a = \frac{20 - 8}{6} = 2$ m/s².
2. $\Delta x = 8 \times 6 + \frac12 \times 2 \times 6^2$, yaitu $48 + 36 = 84$ m.
### Pesawat mendarat
Pesawat menyentuh landasan dengan kecepatan 70 m/s, lalu berhenti setelah 1.225 m.
1. Dari $0 = 70^2 + 2a \times 1.225$, perlambatannya [[2]] m/s².
2. Waktu sampai berhenti $70 : 2 =$ [[35]] s.
### Luas trapesium
Kecepatan kereta mainan tetap 5 m/s selama 4 s, lalu turun lurus menjadi nol pada $t = 10$ s. Berapa perpindahannya?
jawab: 35
satuan: m
keliru: 50 | Kecepatannya tidak terus 5 m/s. Setelah 4 s, luasnya berbentuk segitiga.
keliru: 20 | Itu baru persegi panjangnya. Tambahkan segitiganya.
bahas: Persegi panjang $5 \times 4 = 20$ m dan segitiga $\frac12 \times 6 \times 5 = 15$ m, jadi seluruhnya 35 m.
:::

:::awas
Luas di bawah sumbu waktu bernilai negatif. Untuk **perpindahan**, luas itu dikurangkan. Untuk **jarak**, luas itu ditambahkan.
:::

## Di dunia nyata | Membaca angka percepatan

:::nyata
### "0–100" di iklan mobil
ikon: spidometer
100 km/jam kira-kira 27,8 m/s. Mobil yang mencapainya dalam 8 detik punya percepatan rata-rata sekitar 3,5 m/s².
### Luas di grafik lain
ikon: tetes
Gagasannya berlaku umum. Luas di bawah grafik debit keran adalah volume airnya, dan luas di bawah grafik daya listrik adalah energinya.
:::

## Cek | Uji pemahamanmu

:::cek
Kecepatan sebuah benda turun lurus dari 4 m/s menjadi $-4$ m/s dalam 8 s. Jarak dan perpindahannya adalah …

- [ ] 0 m dan 16 m
- [ ] 32 m dan 0 m
- [x] 16 m dan 0 m
- [ ] 16 m dan 16 m

Petunjuk: Gambarkan grafiknya. Ada dua segitiga yang sama besar.
Pembahasan: Grafiknya memotong sumbu di $t = 4$ s. Setiap segitiga luasnya $\frac12 \times 4 \times 4 = 8$ m. Jaraknya $8 + 8 = 16$ m, dan perpindahannya $8 - 8 = 0$ m.
:::

:::cek
Sebuah troli mulai dari diam dengan percepatan tetap. Dalam 1 detik pertama troli menempuh 3 m. Dalam 2 detik pertama troli menempuh …

- [ ] 6 m
- [x] 12 m
- [ ] 9 m
- [ ] 24 m

Petunjuk: Tanpa kecepatan awal, perpindahannya sebanding dengan $t^2$.
Pembahasan: Waktunya dua kali, jadi perpindahannya $2^2 = 4$ kali, yaitu $4 \times 3 = 12$ m.
:::

:::cek
Grafik kecepatan sebuah motor berupa garis lurus dari 3 m/s saat $t = 2$ s ke 18 m/s saat $t = 7$ s. Percepatannya …

- [x] 3 m/s²
- [ ] 2,6 m/s²
- [ ] 15 m/s²
- [ ] 52,5 m/s²

Petunjuk: Percepatan adalah kemiringan garisnya.
Pembahasan: $\frac{18 - 3}{7 - 2} = 3$ m/s². Angka 52,5 adalah luasnya, yaitu perpindahan dalam meter.
:::
