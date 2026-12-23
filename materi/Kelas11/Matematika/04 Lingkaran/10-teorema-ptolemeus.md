---
judul: Teorema Ptolemeus
soal: 13 | | 8
ringkas: Pada segi empat tali busur, hasil kali kedua diagonal sama dengan jumlah hasil kali sisi yang berhadapan.
pola: matematika
sampul: gambar/kolam.webp
skrip: lingkaran
---

## Teka-teki | Tiga lampu di tepi kolam

![Kolam bundar dengan tiga tiang lampu yang jaraknya sama. Seorang anak berdiri di tepinya, di antara dua tiang](gambar/kolam.webp)

Ketiga tiang lampu ini berjarak sama satu sama lain. Seorang anak berdiri di tepi kolam, di antara dua tiang.

:::tebak tiang
Bandingkan jarak anak itu ke tiang terjauh dengan jumlah jaraknya ke dua tiang lainnya.
- Tiang terjauh lebih jauh
- Jumlah dua lainnya lebih jauh
- * Selalu sama persis
terbukti: Sama persis di mana pun ia berdiri, asal di tepi kolam itu.
meleset: Keduanya selalu sama persis. Coba berjalan mengelilingi kolamnya.
:::

## Cari polanya | Kelilingi kolamnya

:::alat tiga-tiang Berjalan di tepi kolam
Batang atas jarak ke tiang terjauh. Batang bawah jumlah dua jarak lainnya.
misi: kembar | Cari tempat yang jaraknya sama ke dua tiang terdekat
misi: lain | Berjalan sampai tiang terjauhnya bukan A lagi
:::

Kolam ini contoh khusus dari sifat semua segi empat tali busur.

:::alat ptolemeus Sisi dan diagonal
Jingga dan ungu dua pasang sisi yang berhadapan. Hijau kedua diagonalnya.
misi: persegi | Geser titiknya sampai menjadi persegi panjang
misi: lepas | Tarik titik D lepas dari lingkaran
:::

## Kenapa begitu | Dua pasang segitiga sebangun

:::svg gambar/bukti-ptolemeus.svg
Titik $P$ di $BD$ dipilih supaya $\angle DCP = \angle ACB$.
:::

Segitiga sebangun di kiri memberi $AB \times CD = AC \times DP$. Yang di kanan memberi $BC \times DA = AC \times BP$. Jumlahkan keduanya. $DP + BP$ adalah seluruh $BD$, jadi ruas kanannya $AC \times BD$.

## Rumus dan syaratnya | Teorema Ptolemeus

:::rumus Pada segi empat tali busur ABCD
$$AB \times CD + BC \times DA = AC \times BD$$

$AC$ dan $BD$ kedua diagonalnya. Keempat titiknya harus pada satu lingkaran.
:::

Pada persegi panjang, sisi yang berhadapan sama dan kedua diagonalnya sama. Rumusnya menjadi $AB^2 + BC^2 = AC^2$, yaitu [teorema Pythagoras](https://mathshistory.st-andrews.ac.uk/Extras/Ptolemy_theorem/).

## Contoh bertahap | Kalikan yang berhadapan

:::bertahap
### Diagonal trapesium
Trapesium sama kaki punya sisi sejajar 3 cm dan 8 cm, serta kaki 5 cm. Keempat titiknya pada satu lingkaran. Berapa panjang diagonalnya?
1. Kedua diagonalnya sama panjang. Sebut $e$.
2. $e \times e = 3 \times 8 + 5 \times 5 = 49$
3. $e = 7$ cm
### Satu diagonal diketahui
$ABCD$ segi empat tali busur dengan $AB = 25$, $BC = 60$, $CD = 52$, $DA = 39$, dan $AC = 65$ cm. Berapa $BD$?
1. $AB \times CD = 1.300$ dan $BC \times DA =$ [[2340|2.340]]
2. Jumlahnya [[3640|3.640]], dan itu sama dengan $65 \times BD$.
3. $BD =$ [[56]] cm
### Kembali ke kolam
Jarakmu ke tiang terjauh 19 m, dan ke salah satu tiang lainnya 12 m. Berapa jarakmu ke tiang ketiga?
jawab: 7
satuan: m
keliru: 31 | Tiang terjauh adalah jumlah dua lainnya, jadi yang dicari selisihnya.
bahas: Jarak terjauh adalah jumlah dua lainnya, jadi $19 - 12 = 7$ m.
:::

## Jebakan umum | Pasangan yang keliru

:::jebakan
### Mengalikan sisi yang bersebelahan
salah: $AB \times BC + CD \times DA = AC \times BD$
benar: $AB \times CD + BC \times DA = AC \times BD$
### Dipakai di sembarang segi empat
salah: Berlaku untuk semua segi empat
benar: Kalau satu titik lepas dari lingkaran, kedua ruasnya tidak sama lagi
:::

## Cek | Uji pemahamanmu

:::cek
$ABCD$ segi empat tali busur dengan $AB = 4$, $BC = 7$, $CD = 8$, dan $DA = 5$ cm. Hasil kali kedua diagonalnya …

- [ ] 24
- [ ] 68
- [x] 67
- [ ] 1.120

Petunjuk: Kalikan sisi yang berhadapan.
Pembahasan: $4 \times 8 + 7 \times 5 = 67$. Angka 68 berasal dari sisi yang bersebelahan, dan 24 dari menjumlahkan semua sisinya.
:::

:::cek
Sebuah persegi panjang bersisi 20 cm dan 21 cm. Menurut teorema Ptolemeus, diagonalnya …

- [x] 29 cm
- [ ] 41 cm
- [ ] 20,5 cm
- [ ] 6,4 cm

Petunjuk: Kedua diagonal persegi panjang sama panjang.
Pembahasan: $20 \times 20 + 21 \times 21 = 841$, jadi diagonalnya $\sqrt{841} = 29$ cm.
:::

:::cek
Trapesium sama kaki pada sebuah lingkaran punya sisi sejajar 5 cm dan 16 cm. Kakinya masing-masing 8 cm. Panjang diagonalnya …

- [ ] 8,9 cm
- [ ] 21 cm
- [ ] 144 cm
- [x] 12 cm

Petunjuk: Hasil kali kedua diagonalnya adalah kuadrat satu diagonal.
Pembahasan: $5 \times 16 + 8 \times 8 = 144$, jadi diagonalnya 12 cm. Angka 144 masih kuadratnya.
:::
