---
judul: Mengalikan dan Membagi Pangkat
soal: 1, 6, 12, 19, 20
ringkas: Mengalikan 625 dengan 25 bisa selesai tanpa berhitung panjang. Kuncinya ada di banyaknya faktor.
pola: matematika
sampul: gambar/buka-faktor.webp
skrip: berpangkat
---
## Teka-teki | Bisakah $625 \times 25$ dihitung dengan menjumlahkan?

![Empat balok biru dan dua balok jingga, semuanya bertanda 5](gambar/buka-faktor.webp)

Setiap balok adalah satu faktor 5.

:::tanya
$625 = 5^4$ dan $25 = 5^2$. Kalau keduanya dikalikan, hasilnya 5 pangkat berapa?
:::

:::tebak kali
Pilih dugaanmu. Setelah itu, coba susun faktornya di alat.
- $5^8$, pangkatnya dikalikan
- * $5^6$, pangkatnya dijumlahkan
- $25^6$, bilangan pokoknya ikut dikalikan
terbukti: Empat faktor 5 digabung dengan dua faktor 5 menjadi enam faktor 5.
meleset: Coba hitung kotaknya di alat: empat faktor 5 digabung dengan dua faktor 5 menjadi enam faktor 5.
:::

## Cari polanya | Gabungkan atau coret faktornya

:::alat faktor Faktor 5 yang berjajar
Ubah kedua pangkatnya, lalu ganti operasinya. Hitung kotak yang tersisa.
misi: gabung | Buat $5^9$ dari perkalian
misi: coret | Buat $5^3$ dari pembagian
:::

## Kenapa begitu | Pangkat hanya menghitung faktor

:::svg gambar/faktor-berjajar.svg
latar: gambar/faktor-berjajar.webp
Mengalikan menggabungkan faktor, membagi mencoret faktor yang sama.
:::

Saat dikalikan, faktornya digabung sehingga pangkatnya **dijumlahkan**. Saat dibagi, faktor yang sama dicoret sehingga pangkatnya **dikurangkan**.

## Rumus dan syaratnya | Bilangan pokoknya harus sama

:::rumus Pangkat dengan bilangan pokok yang sama
$$a^m \times a^n = a^{m+n}$$
$$\frac{a^m}{a^n} = a^{m-n}, \quad a \ne 0$$
:::

Kalau bilangan pokoknya berbeda, samakan dulu. Misalnya $9 \times 3^4 = 3^2 \times 3^4 = 3^6$. Kalau tidak bisa disamakan, seperti $2^3 \times 5^2$, biarkan saja.

:::contoh Lagu di flashdisk
Flashdisk Bima berkapasitas 16 GB. Satu lagu berukuran sekitar 8 MB. Berapa lagu yang muat? Di komputer, setiap naik satu satuan memori nilainya dikali $2^{10}$: 1 KB = $2^{10}$ byte, 1 MB = $2^{10}$ KB, dan 1 GB = $2^{10}$ MB.

1. Tulis semuanya sebagai pangkat 2: $16 = 2^4$ dan $8 = 2^3$.
2. Ubah GB menjadi MB: $2^4 \times 2^{10} = 2^{14}$ MB.
3. Bagi dengan ukuran satu lagu: $\dfrac{2^{14}}{2^3} = 2^{11}$.
4. Hitung nilainya: $2^{11} = 2^{10} \times 2 = 2.048$.

Jawaban: sekitar 2.048 lagu
:::

:::info Catatan buku
Soal nomor 5 di halaman 40 menulis 1 GB = $2^{10}$ byte. Itu keliru, karena $2^{10}$ byte baru 1 KB. Naik dua satuan lagi, faktornya digabung menjadi $2^{10} \times 2^{10} \times 2^{10}$.
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Kali dan bagi sekaligus
Sederhanakan $\dfrac{7^5 \times 7^4}{7^6}$, lalu hitung nilainya.
1. Kalikan dulu bagian atasnya: $7^5 \times 7^4 = 7^{5+4} = 7^9$.
2. Bagi dengan bagian bawahnya: $\dfrac{7^9}{7^6} = 7^{9-6} = 7^3$.
3. Hitung nilainya: $7^3 = 343$.
### Samakan bilangan pokoknya
Sederhanakan $\dfrac{8 \times 2^6}{2^5}$ menjadi satu pangkat 2.
1. Tulis 8 sebagai pangkat 2: $8 = 2^n$ dengan $n =$ [[3]]
2. Bagian atasnya menjadi 2 pangkat [[9]]
3. Setelah dibagi $2^5$, hasilnya 2 pangkat [[4]]
4. Nilainya [[16]]
### Giliranmu
Berapa nilai $\dfrac{10^7 \times 10^2}{10^6}$?
jawab: 1000
keliru: 3 | Itu pangkatnya. Yang ditanya nilainya, $10^3$.
keliru: 100000000 | Sepertinya pangkat 7 dan 2 dikalikan. Saat bilangannya dikalikan, pangkatnya dijumlahkan.
keliru: 30 | $10^3$ bukan $10 \times 3$.
bahas: $10^{7+2-6} = 10^3 = 1.000$.
:::

## Jebakan umum | Yang berubah hanya pangkatnya

:::jebakan
### Pangkat dikalikan
salah: $5^4 \times 5^2 = 5^8$
benar: $5^4 \times 5^2 = 5^6$
Faktornya digabung, jadi banyaknya dijumlahkan: $4 + 2$.
### Bilangan pokok ikut dikalikan
salah: $5^4 \times 5^2 = 25^6$
benar: Bilangan pokoknya tetap 5
Semua kotak tadi tetap berisi angka 5, tidak ada yang menjadi 25.
### Penjumlahan ikut digabung
salah: $5^4 + 5^2 = 5^6$
benar: $5^4 + 5^2 = 625 + 25 = 650$
Aturan ini hanya untuk perkalian dan pembagian.
:::

## Cek | Uji pemahamanmu

:::cek
Bentuk sederhana dari $\dfrac{4^7}{4^3} \times 4^2$ adalah …

- [ ] $4^2$
- [x] $4^6$
- [ ] $4^{12}$
- [ ] $16^6$

Petunjuk: Kerjakan dari kiri. Membagi berarti mengurangkan pangkat, lalu mengalikan berarti menjumlahkan.
Pembahasan: $4^{7-3} \times 4^2 = 4^4 \times 4^2 = 4^6$. $4^2$ muncul kalau semua pangkat dikurangkan, dan $4^{12}$ kalau semua pangkat dijumlahkan.
:::

:::cek
Hasil dari $9 \times 3^4$ dalam bentuk pangkat adalah …

- [x] $3^6$
- [ ] $3^8$
- [ ] $27^4$
- [ ] $27^5$

Petunjuk: Samakan bilangan pokoknya. $9$ sama dengan $3$ pangkat berapa?
Pembahasan: $9 = 3^2$, jadi $9 \times 3^4 = 3^2 \times 3^4 = 3^6$. Bilangan pokoknya harus disamakan dulu, baru pangkatnya dijumlahkan.
:::

:::cek
Jika $7^n \times 7^3 = 7^{12}$, nilai $n$ adalah …

- [ ] $4$
- [ ] $15$
- [x] $9$
- [ ] $36$

Petunjuk: Pangkatnya dijumlahkan.
Pembahasan: $n + 3 = 12$, jadi $n = 9$. Hasil 4 muncul kalau pangkatnya dikira dikalikan.
:::
