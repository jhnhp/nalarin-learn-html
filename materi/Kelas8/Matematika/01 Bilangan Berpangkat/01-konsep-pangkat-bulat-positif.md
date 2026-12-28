---
judul: Pangkat sebagai Perkalian Berulang
soal: 5, 13
ringkas: Lipat kertas beberapa puluh kali dan tebalnya bisa melewati Bulan. Cari tahu kenapa bilangannya membesar secepat itu.
pola: matematika
sampul: gambar/buka-kertas.webp
skrip: berpangkat
---
## Teka-teki | Berapa lipatan sampai ke Bulan?

![Anak menunjuk tumpukan kertas yang menjulang di bawah Bulan](gambar/buka-kertas.webp)

Selembar kertas tebalnya kira-kira 0,1 mm. Lipat dua, lalu lipat lagi, dan lagi. Andaikan kertasnya cukup lebar untuk dilipat terus.

:::tebak bulan
Jarak Bumi ke Bulan sekitar 384.400 km. Kira-kira berapa lipatan supaya tumpukannya setebal itu?
- * Puluhan
- Ribuan
- Jutaan
terbukti: Cukup 42 lipatan. Buktikan sendiri dengan alat di bawah.
meleset: Ternyata cukup 42 lipatan. Buktikan sendiri dengan alat di bawah.
:::

## Cari polanya | Lipat, lalu hitung lapisannya

:::alat lipat Tumpukan kertas yang terus dilipat
Di tangga ini, naik satu lipatan berarti tebalnya menjadi dua kali lipat.
misi: monas | Temukan lipatan pertama yang membuat tumpukan lebih tinggi dari Monas
misi: bulan | Temukan lipatan pertama yang membuat tumpukan melewati Bulan
:::

Tinggi [Monas](https://www.indonesia.travel/id-id/muslim-friendly-travel/attraction/monumen-nasional/) dan [Gunung Everest](https://www.aljazeera.com/news/2020/12/8/mt-everest-nepal-china-announce-revised-height-at-8848-metres) serta [jarak Bulan](https://science.nasa.gov/moon/facts/) dibulatkan. Kertas sungguhan jauh lebih sulit dilipat. Pada 2002, seorang siswa SMA di Amerika Serikat berhasil [melipatnya 12 kali](https://www.sciencenews.org/article/folding-paper-half-twelve-times).

## Kenapa begitu | Setiap lipatan mengalikan dengan 2

:::svg gambar/lipat-kertas.svg
latar: gambar/lipat-kertas.webp
Setiap lipatan mengalikan banyak lapisan dengan 2.
:::

Lipatan tidak *menambah* 2 lapis, tetapi *mengalikan* dengan 2. Setelah 6 lipatan ada $2 \times 2 \times 2 \times 2 \times 2 \times 2 = 64$ lapis. Supaya singkat, perkalian berulang ini ditulis $2^6$.

:::alat tanda Bagaimana kalau yang dikalikan negatif?
Naikkan pangkatnya satu per satu, lalu perhatikan sisi mana yang didatangi titiknya.
:::

Setiap dua faktor negatif menghasilkan bilangan positif. Jadi pangkat **genap** memberi hasil positif, dan pangkat **ganjil** memberi hasil negatif.

## Rumus dan syaratnya | Pangkat menghitung banyaknya faktor

:::definisi Bilangan berpangkat
$$a^n = \underbrace{a \times a \times \dots \times a}_{n \text{ faktor}}$$

$a$ disebut **bilangan pokok** (basis), dan $n$ disebut **pangkat** (eksponen).
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Ragi di adonan
Misalkan banyak sel ragi menjadi dua kali lipat setiap 90 menit. Mula-mula ada 10 sel. Berapa banyaknya setelah 6 jam?
1. Samakan satuannya: 6 jam = 360 menit.
2. Hitung berapa kali menjadi dua kali lipat: $360 : 90 = 4$ kali.
3. Empat kali dikali 2 berarti dikali $2^4 = 16$.
4. Kalikan dengan jumlah awalnya: $10 \times 16 = 160$ sel.
### Pesan berantai
Rani mengirim undangan ke 3 teman. Setiap penerima meneruskannya ke 3 orang baru. Berapa orang baru yang menerima undangan pada putaran ke-4?
1. Putaran ke-1 ada 3 orang. Setiap putaran, banyaknya dikali [[3]].
2. Pada putaran ke-4 ada [[4]] faktor 3.
3. Jadi ada $3^4 =$ [[81]] orang baru.
### Kertas yang dipotong
Selembar kertas dipotong menjadi 4 bagian. Setiap bagian dipotong lagi menjadi 4, dan seterusnya. Berapa potong kertas setelah 3 kali memotong?
jawab: 64
satuan: potong
keliru: 12 | Itu $4 \times 3$. Setiap kali memotong, banyaknya **dikali** 4.
keliru: 81 | Itu $3^4$. Bilangan pokoknya 4, karena setiap potongan menjadi 4 bagian.
keliru: 16 | Itu baru dua kali memotong.
bahas: Ada tiga faktor 4, jadi $4^3 = 4 \times 4 \times 4 = 64$ potong.
:::

## Jebakan umum | Dua hal yang sering tertukar

:::jebakan
### Pangkat bukan perkalian biasa
salah: $2^6 = 2 \times 6$
benar: $2^6$ berarti enam faktor 2, hasilnya 64
Pangkat memberi tahu *berapa kali* bilangan pokoknya dipakai sebagai faktor.
### Tanda kurung mengubah hasil
salah: $-5^2 = 25$
benar: $(-5)^2 = 25$, sedangkan $-5^2 = -25$
Tanpa kurung, yang dipangkatkan hanya angka 5. Tanda minusnya dipasang sesudahnya.
:::

## Cek | Uji pemahamanmu

:::cek
Nilai dari $(-2)^5$ adalah …

- [ ] $-10$
- [ ] $10$
- [x] $-32$
- [ ] $32$

Petunjuk: Ada lima faktor $-2$. Apakah lima bilangan genap atau ganjil?
Pembahasan: $(-2)(-2)(-2)(-2)(-2) = 16 \times (-2) = -32$. Pangkatnya ganjil, jadi hasilnya negatif. $-10$ muncul kalau $-2$ dikalikan 5.
:::

:::cek
Tumpukan kertas yang sudah dilipat 10 kali dilipat sekali lagi. Apa yang terjadi pada tebalnya?

- [ ] Bertambah 2 lapis
- [ ] Bertambah 0,1 mm
- [ ] Menjadi 11 kali tebal semula
- [x] Menjadi dua kali lipat

Petunjuk: Bandingkan $2^{10}$ dan $2^{11}$.
Pembahasan: $2^{11} = 2^{10} \times 2$. Berapa pun tebalnya sekarang, satu lipatan lagi mengalikannya dengan 2.
:::

:::cek
$7^4$ berarti …

- [x] $7 \times 7 \times 7 \times 7$
- [ ] $7 \times 4$
- [ ] $4 \times 4 \times 4 \times 4 \times 4 \times 4 \times 4$
- [ ] $7 + 7 + 7 + 7$

Petunjuk: Angka kecil di atas menunjukkan berapa kali bilangan pokoknya muncul.
Pembahasan: Bilangan pokoknya 7 dan muncul 4 kali sebagai faktor. $7 \times 4$ adalah penjumlahan 7 sebanyak 4 kali.
:::
