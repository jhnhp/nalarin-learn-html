---
judul: Menghitung dengan Akar
soal: 9
ringkas: Tiga apel tambah dua apel, lima apel. Apakah akar juga begitu? Sambung batangnya dan bandingkan.
pola: matematika
sampul: gambar/buka-batang.webp
skrip: berpangkat
---
## Teka-teki | Apakah $\sqrt2 + \sqrt3$ sama dengan $\sqrt5$?

![Batang biru, hijau, dan jingga sepanjang akar 2, akar 3, dan akar 5](gambar/buka-batang.webp)

:::tebak lima
Tanpa kalkulator, mana yang lebih panjang: batang $\sqrt2$ disambung batang $\sqrt3$, atau satu batang $\sqrt5$?
- * Sambungannya lebih panjang
- Batang $\sqrt5$ lebih panjang
- Sama panjang
terbukti: Sambungannya sekitar 3,15, sedangkan $\sqrt5$ hanya sekitar 2,24.
meleset: Sambungannya sekitar 3,15, sedangkan $\sqrt5$ hanya sekitar 2,24. Isi akar tidak boleh langsung dijumlahkan.
:::

## Cari polanya | Sambung batangnya

:::alat batang Berapa batang √3 yang sama panjang?
Pilih batang atas, lalu tambah batang $\sqrt3$ di bawahnya sampai ujungnya sejajar.
misi: satu | Ganti $\sqrt{12}$ dengan beberapa batang $\sqrt3$
misi: dua | Ganti $\sqrt{12} + \sqrt{27}$ dengan beberapa batang $\sqrt3$
:::

## Kenapa begitu | Hanya batang yang sama yang bisa dihitung

:::svg gambar/akar-sejenis.svg
latar: gambar/akar-sejenis.webp
Hanya batang yang sama panjang yang bisa dihitung sekaligus.
:::

Akar yang isinya sama disebut **akar sejenis**. $\sqrt{12}$ dan $\sqrt{27}$ terlihat berbeda, tetapi keduanya tersusun dari batang $\sqrt3$. Jadi **sederhanakan dulu, baru jumlahkan**.

## Rumus dan syaratnya | Jumlah harus sejenis, kali tidak

:::rumus Operasi bentuk akar
$$a\sqrt{m} + b\sqrt{m} = (a + b)\sqrt{m}$$
$$a\sqrt{m} - b\sqrt{m} = (a - b)\sqrt{m}$$
$$a\sqrt{p} \times b\sqrt{q} = ab\sqrt{pq}$$

Isi akarnya tidak boleh negatif. Untuk perkalian, akarnya tidak perlu sejenis.
:::

:::contoh Luas persegi panjang
Sebuah persegi panjang panjangnya $3\sqrt6$ cm dan lebarnya $2\sqrt2$ cm. Berapa luasnya?

1. Kalikan panjang dan lebarnya: $3\sqrt6 \times 2\sqrt2 = (3 \times 2)\sqrt{6 \times 2} = 6\sqrt{12}$.
2. Sederhanakan: $\sqrt{12} = 2\sqrt3$, jadi $6 \times 2\sqrt3 = 12\sqrt3$.

Jawaban: $12\sqrt3$ cm²
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Tiga akar yang ternyata sejenis
Hitung $2\sqrt{27} + \sqrt{12} - \sqrt3$.
1. Sederhanakan setiap akar: $\sqrt{27} = 3\sqrt3$ dan $\sqrt{12} = 2\sqrt3$.
2. Masukkan ke soalnya: $2 \times 3\sqrt3 + 2\sqrt3 - \sqrt3 = 6\sqrt3 + 2\sqrt3 - \sqrt3$.
3. Hitung angka di depannya: $6 + 2 - 1 = 7$. Hasilnya $7\sqrt3$.
### Isi langkahnya
Hitung $\sqrt{80} - \sqrt5$ dalam bentuk $k\sqrt5$.
1. Bilangan kuadrat terbesar yang membagi 80 adalah [[16]]
2. Jadi $\sqrt{80}$ sama dengan $\sqrt5$ dikali [[4]]
3. $\sqrt5$ sama dengan $1\sqrt5$, jadi $k =$ [[3]]
### Kalikan
Hitung $2\sqrt3 \times 5\sqrt3$.
jawab: 30
keliru: 10 | Itu baru $2 \times 5$. Akarnya juga dikalikan: $\sqrt3 \times \sqrt3 = 3$.
keliru: 90 | $\sqrt3 \times \sqrt3 = \sqrt9 = 3$, bukan 9.
keliru: 21 | Angka di depan akar dikalikan, bukan dijumlahkan.
bahas: $(2 \times 5) \times \sqrt{3 \times 3} = 10 \times 3 = 30$.
:::

## Jebakan umum | Jangan gabungkan isinya

:::jebakan
### Isi akar dijumlahkan
salah: $\sqrt2 + \sqrt3 = \sqrt5$
benar: $\sqrt2 + \sqrt3$ dibiarkan saja
Batangnya berbeda panjang, jadi tidak bisa dihitung sekaligus.
### Menyerah karena tidak sejenis
salah: $\sqrt{12} + \sqrt{27}$ tidak bisa dihitung
benar: $\sqrt{12} + \sqrt{27} = 5\sqrt3$
Sederhanakan dulu sebelum memutuskan.
:::

## Cek | Uji pemahamanmu

:::cek
Hasil dari $\sqrt{20} + \sqrt{45}$ adalah …

- [ ] $\sqrt{65}$
- [ ] $5\sqrt{10}$
- [ ] $13\sqrt5$
- [x] $5\sqrt5$

Petunjuk: Sederhanakan dulu masing-masing akarnya.
Pembahasan: $\sqrt{20} = 2\sqrt5$ dan $\sqrt{45} = 3\sqrt5$, jumlahnya $5\sqrt5$. $\sqrt{65}$ muncul kalau isi akarnya langsung dijumlahkan.
:::

:::cek
Hasil dari $3\sqrt2 \times \sqrt{10}$ adalah …

- [x] $6\sqrt5$
- [ ] $3\sqrt{12}$
- [ ] $12\sqrt5$
- [ ] $30\sqrt2$

Petunjuk: Kalikan isi akarnya, lalu sederhanakan.
Pembahasan: $3\sqrt{2 \times 10} = 3\sqrt{20} = 3 \times 2\sqrt5 = 6\sqrt5$. $3\sqrt{12}$ muncul kalau isi akarnya dijumlahkan, dan $12\sqrt5$ kalau angka 4 lupa ditarik akarnya.
:::

:::cek
Hasil dari $7\sqrt5 - \sqrt5$ adalah …

- [ ] $7$
- [ ] $6$
- [x] $6\sqrt5$
- [ ] $7\sqrt5$

Petunjuk: $\sqrt5$ sama dengan $1\sqrt5$.
Pembahasan: Tujuh batang $\sqrt5$ diambil satu, tersisa enam batang: $6\sqrt5$.
:::
