---
judul: Menentukan Orde dari Data
soal: 9, 15
ringkas: Bandingkan dua percobaan yang hanya satu konsentrasinya berubah, lalu cari pangkat yang cocok dengan perubahan lajunya.
pola: sains
sampul: gambar/iodin-memudar.webp
skrip: kinetika
---

## Masalah | Warna yang memudar

![Rak berisi empat tabung larutan iodin, dari cokelat tua sampai hampir bening. Di sebelahnya ada botol aseton, buku catatan bertabel, pensil, dan jam sukat](gambar/iodin-memudar.webp)

Aseton dan asam membuat warna cokelat iodin memudar. Waktunya dicatat dengan jam sukat.

:::tanya
Dari tabel di buku catatan itu, bagaimana menemukan orde setiap pereaksi?
:::

## Tebak dulu | Dua perubahan sekaligus

:::tebak campur
[A] dan [B] dibuat 2 kali bersamaan. Lajunya menjadi 4 kali. Berapa orde A?
- 1
- 2
- * belum bisa ditentukan
terbukti: Bisa jadi karena A saja, B saja, atau keduanya. Ubahlah satu pereaksi setiap kali.
meleset: Belum bisa ditentukan. Bisa jadi karena A saja, B saja, atau keduanya. Ubahlah satu pereaksi setiap kali.
:::

## Simulasi | Memilih dua percobaan

:::alat banding Data reaksi NO dan hidrogen
Pilih dua baris, lalu coba ordenya.
misi: pasangan | Pilih pasangan yang hanya mengubah NO
misi: no | Temukan orde NO
misi: hidrogen | Temukan orde hidrogen
:::

## Konsep dan contoh | Tiga langkah

:::alur Mencari orde A
Pilih dua percobaan yang [B]-nya sama dan [A]-nya berbeda
Hitung berapa kali [A] berubah, dan berapa kali lajunya berubah
Cari pangkat yang cocok, misalnya $2^x = 4$ berarti $x = 2$
:::

:::bertahap
### Aseton dan iodin
Tentukan persamaan lajunya. Konsentrasi asamnya sama di semua percobaan.

| No. | [aseton] (M) | $[\mathrm{I_2}]$ (M) | Laju (M/⁠s) |
|---|---|---|---|
| 1 | 0,4 | 0,001 | $2 \times 10^{-6}$ |
| 2 | 0,8 | 0,001 | $4 \times 10^{-6}$ |
| 3 | 0,8 | 0,002 | $4 \times 10^{-6}$ |

1. Percobaan 1 dan 2: [aseton] 2 kali, lajunya 2 kali. $2^x = 2$, jadi $x = 1$.
2. Percobaan 2 dan 3: $[\mathrm{I_2}]$ 2 kali, lajunya tetap. $2^y = 1$, jadi $y = 0$.
3. Persamaan lajunya $r = k[\text{aseton}]$. Iodin [tidak memengaruhi lajunya](https://www.tau.ac.il/~phchlab/exp-kinetics-theory.html).
### Reaksi P dan Q
Lengkapi langkah untuk mencari kedua ordenya.

| No. | [P] (M) | [Q] (M) | Laju (M/⁠s) |
|---|---|---|---|
| 1 | 0,05 | 0,02 | 0,004 |
| 2 | 0,05 | 0,06 | 0,036 |
| 3 | 0,15 | 0,02 | 0,012 |

1. Percobaan 1 dan 2: [Q] 3 kali, lajunya [[9]] kali.
2. Orde Q adalah [[2]]
3. Percobaan 1 dan 3: [P] 3 kali, lajunya [[3]] kali.
4. Orde P adalah [[1]]
### Laju yang belum diukur
Berapa laju reaksi ini kalau [X] 0,4 M dan [Y] 0,2 M?

| No. | [X] (M) | [Y] (M) | Laju (M/⁠s) |
|---|---|---|---|
| 1 | 0,2 | 0,1 | 0,006 |
| 2 | 0,4 | 0,1 | 0,012 |
| 3 | 0,2 | 0,3 | 0,054 |

jawab: 0,048
satuan: M/⁠s
keliru: 0,024 | Orde Y itu 2. Kalau [Y] 2 kali, lajunya 4 kali.
keliru: 0,012 | Itu baru pengaruh X. Hitung juga pengaruh Y.
keliru: 0,096 | Orde X itu 1, bukan 2. Bandingkan percobaan 1 dan 2.
keliru: 0,018 | Pengaruhnya dikalikan, bukan dijumlahkan.
bahas: Orde X 1 dan orde Y 2. Dari percobaan 1, [X] 2 kali dan [Y] 2 kali. Lajunya $2 \times 2^2 \times 0,006$, yaitu 0,048 M/⁠s.
:::

:::info Catatan buku
Reaksi di halaman 169 belum setara, seharusnya $\mathrm{2NO + Cl_2 \rightarrow 2NOCl}$. Di tabel halaman 171, konsentrasi $\mathrm{Na_2S_2O_3}$ pada percobaan 3 seharusnya 0,3 M, bukan 0,03 M.
:::

## Di dunia nyata | Laju yang diukur berkala

:::nyata
### Tanggal kedaluwarsa obat
ikon: kalender
Pabrik menyimpan contoh obat pada suhu tertentu, lalu mengukur kadarnya berkala. Dari data itu [tanggal kedaluwarsanya ditentukan](https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-technical-guides/expiration-dating-and-stability-testing-human-drug-products).
### Laju di detik-detik awal
ikon: jam
Kimiawan mengukur laju di awal reaksi. Saat itu konsentrasinya masih sama dengan yang ditakar.
:::

## Cek | Uji pemahamanmu

:::cek
Untuk mencari orde terhadap A, bandingkan dua percobaan yang …

- [x] [B]-nya sama dan [A]-nya berbeda
- [ ] [A]-nya sama dan [B]-nya berbeda
- [ ] [A] dan [B]-nya sama-sama berbeda
- [ ] lajunya sama

Petunjuk: Hanya satu hal yang boleh berubah.
Pembahasan: Kalau hanya [A] yang berubah, perubahan lajunya pasti karena A.
:::

:::cek
[B] tetap, [A] dibuat 4 kali, dan lajunya menjadi 4 kali. Orde terhadap A adalah …

- [ ] 0
- [x] 1
- [ ] 2
- [ ] 4

Petunjuk: Cari $x$ dari $4^x = 4$.
Pembahasan: $4^1 = 4$, jadi ordenya 1.
:::

:::cek
Persamaan laju yang cocok dengan data ini adalah …

| No. | [A] (M) | [B] (M) | Laju (M/⁠s) |
|---|---|---|---|
| 1 | 0,3 | 0,1 | 0,02 |
| 2 | 0,6 | 0,1 | 0,02 |
| 3 | 0,6 | 0,2 | 0,04 |

- [ ] $r = k[\mathrm{A}][\mathrm{B}]$
- [ ] $r = k[\mathrm{A}]$
- [x] $r = k[\mathrm{B}]$
- [ ] $r = k[\mathrm{B}]^2$

Petunjuk: Bandingkan percobaan 1 dan 2, lalu 2 dan 3.
Pembahasan: Percobaan 1 dan 2: [A] 2 kali, lajunya tetap, jadi A berorde 0. Percobaan 2 dan 3: [B] 2 kali, lajunya 2 kali, jadi B berorde 1.
:::
