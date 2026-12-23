---
judul: Mengalikan dan Membagi Pangkat
soal: 1, 6, 12, 19, 20
---
Berapa hasil $5^4 \times 5^2$? Kamu bisa menghitung $625 \times 25$, tetapi ada jalan yang jauh lebih singkat: hitung saja banyak faktornya.

![Empat faktor 5 dikali dua faktor 5 menjadi enam faktor 5. Enam faktor 5 dibagi dua faktor 5 menyisakan empat faktor 5](gambar/faktor-berjajar.svg "Mengalikan menggabungkan faktor, membagi mencoret faktor yang sama."){520}

Saat dikalikan, faktornya digabung sehingga pangkatnya **dijumlahkan**. Saat dibagi, faktor yang sama dicoret sehingga pangkatnya **dikurangkan**.

:::rumus Pangkat dengan bilangan pokok yang sama
$$a^m \times a^n = a^{m+n}$$
$$\frac{a^m}{a^n} = a^{m-n}, \quad a \ne 0$$
:::

:::awas Tiga kesalahan yang sering terjadi
- Pangkat dijumlahkan, bukan dikalikan: $5^4 \times 5^2 = 5^6$, bukan $5^8$.
- Bilangan pokoknya tetap: $5^4 \times 5^2$ bukan $25^6$.
- Bilangan pokok yang berbeda tidak bisa digabung: $2^3 \times 5^2$ dibiarkan saja.
:::

:::contoh
Sederhanakan $\dfrac{7^5 \times 7^4}{7^6}$, lalu hitung nilainya.

1. Kalikan dulu bagian atasnya: $7^5 \times 7^4 = 7^{5+4} = 7^9$.
2. Bagi dengan bagian bawahnya: $\dfrac{7^9}{7^6} = 7^{9-6} = 7^3$.
3. Hitung nilainya: $7^3 = 7 \times 7 \times 7 = 343$.

Jawaban: $7^3 = 343$
:::

## Memori komputer dan pangkat 2

Komputer menghitung memori dengan pangkat 2. Setiap naik satu satuan, nilainya dikali $2^{10} = 1.024$: 1 KB = $2^{10}$ byte, 1 MB = $2^{10}$ KB, dan 1 GB = $2^{10}$ MB.

:::contoh Contoh: lagu di flashdisk
Flashdisk Bima berkapasitas 16 GB. Satu lagu berukuran sekitar 8 MB. Berapa lagu yang muat?

1. Tulis semuanya sebagai pangkat 2: $16 = 2^4$ dan $8 = 2^3$.
2. Ubah GB menjadi MB: $16 \text{ GB} = 2^4 \times 2^{10} \text{ MB} = 2^{14} \text{ MB}$.
3. Bagi dengan ukuran satu lagu: $\dfrac{2^{14}}{2^3} = 2^{11}$.
4. Hitung nilainya: $2^{11} = 2^{10} \times 2 = 2.048$.

Jawaban: sekitar 2.048 lagu
:::

:::info Catatan buku
Soal nomor 5 di halaman 40 menulis 1 GB = $2^{10}$ byte. Itu keliru, karena $2^{10}$ byte baru 1 KB.
:::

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
