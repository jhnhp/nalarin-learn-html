---
judul: Pangkat, Akar, dan Bentuk Baku
soal: 13, 14, 15 | 10, 11 | 7, 11, 12, 14, 19, 20
ringkas: Bilangan yang sangat besar, sangat kecil, atau berakar terlihat menakutkan. Tulis ulang bentuknya, dan hitungannya menjadi pendek.
pola: tka
skrip: bilangan
lama: latihan-dan-kuis-smp-01
---
## Peta konsep | Tulis ulang sebelum menghitung

| Tanda di soal | Tulis ulang menjadi |
|---|---|
| Pangkat dengan bilangan pokok berbeda | [Bilangan pokok yang sama](/Kelas8/Matematika/01 Bilangan Berpangkat#sifat-perkalian-pembagian-pangkat), misalnya $9^2 = 3^4$ |
| Pangkat nol atau negatif | [1 atau kebalikannya](/Kelas8/Matematika/01 Bilangan Berpangkat#pangkat-nol-dan-negatif) |
| Ukuran sel, jarak planet, jumlah penduduk | [Bentuk baku](/Kelas8/Matematika/01 Bilangan Berpangkat#notasi-ilmiah-bentuk-baku) |
| Akar yang bukan bilangan bulat | [Akar paling sederhana](/Kelas8/Matematika/01 Bilangan Berpangkat#menyederhanakan-bentuk-akar), misalnya $\sqrt{18} = 3\sqrt2$ |

:::rumus Sifat yang paling sering dipakai
$$a^m \times a^n = a^{m+n} \qquad \frac{a^m}{a^n} = a^{m-n}$$
$$(a^m)^n = a^{m \times n} \qquad a^{-n} = \frac{1}{a^n}$$
$$\sqrt{a} \times \sqrt{b} = \sqrt{ab}$$
Untuk akar, $a$ dan $b$ tidak negatif.
:::

Beberapa soal hanya bertanya apakah sebuah bilangan [rasional](/Kelas7/Matematika/02 Bilangan Rasional#definisi-bilangan-rasional), yaitu bisa ditulis sebagai pecahan dari dua bilangan bulat.

:::svg gambar/rasional-irasional.svg
Sederhanakan dulu, baru putuskan. Tanda akar tidak selalu berarti irasional.
:::

## Bedah contoh soal | Di mana letak sebuah akar?

Luas persegi ini bisa kamu geser. Panjang sisinya adalah akar dari luasnya.

:::alat akar Sisi dari sebuah luas
Persegi putus-putus adalah dua persegi terdekat yang sisinya bilangan bulat.
misi: bulat | Temukan luas di atas 30 yang sisinya bilangan bulat
misi: mepet | Temukan luas terbesar yang sisinya masih di antara 6 dan 7
:::

:::contoh Bilangan bulat di antara dua akar
Berapa banyak bilangan bulat di antara $-\sqrt{20}$ dan $\sqrt{40}$?
1. $\sqrt{20}$ terletak di antara $\sqrt{16} = 4$ dan $\sqrt{25} = 5$. Jadi yang terkecil adalah $-4$.
2. $\sqrt{40}$ terletak di antara $\sqrt{36} = 6$ dan $\sqrt{49} = 7$. Jadi yang terbesar adalah 6.
3. Dari $-4$ sampai 6 ada 4 bilangan negatif, nol, dan 6 bilangan positif: $4 + 1 + 6 = 11$.
Jawaban: 11 bilangan
:::

:::contoh Diagonal dari luas
Sebuah taplak persegi luasnya 72 dm². Berapa panjang diagonalnya?
1. Kuadrat sisinya sama dengan luasnya, yaitu 72. Sisinya sendiri tidak perlu dihitung.
2. Dengan [teorema Pythagoras](/Kelas8/Matematika/02 Teorema Pythagoras#menghitung-hipotenusa-sisi-tegak), kuadrat diagonalnya $72 + 72 = 144$.
3. Diagonalnya $\sqrt{144} = 12$ dm.
Jawaban: 12 dm
:::

:::contoh Mengkuadratkan jumlah akar
Berapa nilai $(\sqrt8 + \sqrt2)^2$?
1. Sederhanakan supaya akarnya sejenis: $\sqrt8 = 2\sqrt2$.
2. Jumlahkan: $2\sqrt2 + \sqrt2 = 3\sqrt2$.
3. Kuadratkan: $(3\sqrt2)^2 = 9 \times 2 = 18$.
Jawaban: 18
:::

:::bertahap
### Tumpukan kertas
Misalkan tebal selembar kertas $8 \times 10^{-5}$ m. Berapa tinggi tumpukan 3.000 lembar dalam bentuk baku?
1. Tulis 3.000 dalam bentuk baku: $3 \times 10^3$.
2. Kalikan angka depannya, lalu jumlahkan pangkatnya: $3 \times 8 = 24$ dan $10^3 \times 10^{-5} = 10^{-2}$.
3. $24 \times 10^{-2}$ belum baku, karena angka depannya harus dari 1 sampai kurang dari 10.
4. $24 = 2,4 \times 10^1$, jadi tingginya $2,4 \times 10^{-1}$ m, yaitu 24 cm.
### Samakan bilangan pokoknya
Berapa nilai $(8^2 \times 2^5) : 4^4$?
1. Semuanya pangkat dari 2: $8^2 = (2^3)^2 = 2^6$.
2. Pembaginya $4^4 = (2^2)^4$, yaitu 2 pangkat [[8]].
3. Pembilangnya $2^6 \times 2^5$, yaitu 2 pangkat [[11]].
4. Kurangkan pangkatnya, lalu hitung. Hasilnya [[8]].
### Air untuk satu kota
Sebuah kota berpenduduk $2,5 \times 10^6$ jiwa. Misalkan setiap orang memakai 120 liter air sehari. Pemakaian seluruh kota adalah $3 \times 10^n$ liter. Berapa nilai $n$?
jawab: 8
keliru: 7 | 120 adalah $1,2 \times 10^2$, bukan $1,2 \times 10$.
keliru: 6 | Pangkat dari 120 belum ikut dihitung.
keliru: 12 | Pangkatnya dijumlahkan, bukan dikalikan.
bahas: $120 = 1,2 \times 10^2$. Angka depannya $2,5 \times 1,2 = 3$ dan pangkatnya $6 + 2 = 8$, jadi $n = 8$.
:::

:::contoh Pangkat nol, negatif, dan pecahan
Berapa nilai $2^{-2} + 7^0 - (\frac12)^3$?
1. Hitung satu per satu: $2^{-2} = \frac14$, $7^0 = 1$, dan $(\frac12)^3 = \frac18$.
2. Samakan penyebutnya: $\frac28 + \frac88 - \frac18 = \frac98$.
Jawaban: $\frac98$
:::

## Jebakan umum | Aturan yang tertukar

:::jebakan
### Pangkat negatif bukan bilangan negatif
salah: $2^{-3} = -8$
benar: $2^{-3} = \frac18$
Tanda negatif di pangkat berarti kebalikan. Hasilnya tetap positif.
### Akar tidak bisa dibagi ke tiap suku
salah: $\sqrt{9 + 16} = 3 + 4$
benar: $\sqrt{9 + 16} = \sqrt{25} = 5$
Aturan memecah akar hanya berlaku untuk perkalian dan pembagian.
### Berpola belum tentu berulang
salah: 0,121221222… rasional karena ada polanya
benar: Bilangan itu irasional
Banyak angka 2 terus bertambah, jadi tidak ada kelompok angka yang berulang sama. Bandingkan dengan 0,121212… yang rasional.
:::

## Latihan berwaktu | Tiga soal, 7,5 menit

:::cek
Bilangan mana yang irasional?
- [ ] $\sqrt{0,49}$
- [ ] 0,454545…
- [x] $\sqrt3 + \sqrt{12}$
- [ ] $\sqrt2 \times \sqrt{18}$
Petunjuk: Sederhanakan setiap pilihan sebelum memutuskan.
Pembahasan: $\sqrt3 + \sqrt{12} = \sqrt3 + 2\sqrt3 = 3\sqrt3$, masih memuat akar. Yang lain rasional: $\sqrt{0,49} = 0,7$, 0,454545… berulang, dan $\sqrt2 \times \sqrt{18} = \sqrt{36} = 6$.
:::

:::cek
Panjang sebuah bakteri $2 \times 10^{-6}$ m. Berapa panjangnya pada foto yang diperbesar 4.000 kali?
- [x] 8 mm
- [ ] 8 cm
- [ ] 0,8 mm
- [ ] 2 mm
Petunjuk: 1 mm sama dengan $10^{-3}$ m.
Pembahasan: $2 \times 10^{-6} \times 4 \times 10^3 = 8 \times 10^{-3}$ m, yaitu 8 mm.
:::

:::cek
Bentuk sederhana dari $\sqrt{98} - \sqrt{18} + \sqrt8$ adalah …
- [ ] $2\sqrt{22}$
- [x] $6\sqrt2$
- [ ] $8\sqrt2$
- [ ] $12\sqrt2$
Petunjuk: Cari faktor kuadrat terbesar di dalam setiap akar.
Pembahasan: $\sqrt{98} = 7\sqrt2$, $\sqrt{18} = 3\sqrt2$, dan $\sqrt8 = 2\sqrt2$. Jadi $7\sqrt2 - 3\sqrt2 + 2\sqrt2 = 6\sqrt2$.
:::
