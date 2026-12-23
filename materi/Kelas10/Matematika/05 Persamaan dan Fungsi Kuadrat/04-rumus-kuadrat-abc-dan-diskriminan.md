---
judul: Rumus ABC
soal: 8
ringkas: Melengkapkan kuadrat selalu berhasil, tetapi langkahnya panjang. Kerjakan sekali dengan huruf, lalu pakai hasilnya selamanya.
pola: matematika
sampul: gambar/buku-catatan.webp
skrip: kuadrat
---

## Teka-teki | Tidak ada pasangan yang cocok

![Buku catatan bertuliskan x kuadrat tambah 3x kurang 5 sama dengan 0, di sebelah kalkulator dan pensil](gambar/buku-catatan.webp)

Tidak ada dua bilangan bulat yang jumlahnya 3 dan hasil kalinya $-5$. Persamaan ini tidak bisa difaktorkan dengan cara biasa.

:::tanya
Adakah satu rumus yang berlaku untuk semua persamaan kuadrat?
:::

## Cari polanya | Langkah yang sama, dengan huruf

Persamaan di tab pertama dilengkapkan seperti biasa. Tab kedua mengulang langkah yang sama, tetapi angkanya diganti huruf.

:::sisi
### Dengan angka
$$2x^2 + 6x + 1 = 0$$

Bagi dengan 2, lalu lengkapkan.

$$x^2 + 3x = -\frac12$$
$$\left(x + \frac32\right)^2 = \frac74$$

Akarkan, lalu satukan penyebutnya.

$$x = \frac{-3 \pm \sqrt{7}}{2}$$
### Dengan huruf
$$ax^2 + bx + c = 0$$

Bagi dengan $a$, lalu lengkapkan.

$$x^2 + \frac{b}{a}x = -\frac{c}{a}$$
$$\left(x + \frac{b}{2a}\right)^2 = \frac{b^2 - 4ac}{4a^2}$$

Akarkan, lalu satukan penyebutnya.

$$x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$$
:::

## Rumus dan syaratnya | Satu untuk semua

:::rumus Rumus ABC
$$x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$$

Tanda $\pm$ berarti dihitung dua kali: sekali dengan tambah, sekali dengan kurang. Ruas kanan persamaannya harus nol.
:::

:::alat abc Ubah a, b, dan c
Titik di garis bilangan menunjukkan letak akarnya.
misi: limadua | Dengan $a = 1$, buat persamaan yang akarnya $-2$ dan 5
misi: sama | Buat persamaan yang kedua akarnya sama, dengan $b$ bukan nol
misi: takbulat | Dengan $a$ lebih dari 1, buat akar yang bukan bilangan bulat
:::

Rumus ini selalu bisa dipakai, tetapi tidak selalu paling cepat.

| Bentuk persamaannya | Cara tercepat |
|---|---|
| Tidak ada suku $x$ | Sendirikan $x^2$, lalu akarkan |
| Tidak ada konstanta | Keluarkan faktor $x$ |
| Pasangan bilangannya mudah ditemukan | Faktorkan |
| Selain itu | Rumus ABC |

## Contoh bertahap | Hitung bagian dalam akar dulu

:::bertahap
### Persamaan di buku catatan
Selesaikan $x^2 + 3x - 5 = 0$.
1. Tulis $a = 1$, $b = 3$, dan $c = -5$.
2. Bagian dalam akarnya $3^2 - 4 \times 1 \times (-5) = 9 + 20 = 29$.
3. Akarnya $x = \frac{-3 + \sqrt{29}}{2}$ dan $x = \frac{-3 - \sqrt{29}}{2}$, kira-kira 1,19 dan $-4,19$.
### Akarnya bisa disederhanakan
Selesaikan $2x^2 - 8x + 5 = 0$.
1. Karena $b = -8$, nilai $-b$ adalah [[8]].
2. Bagian dalam akarnya $64 - 40 =$ [[24]].
3. Penyebutnya $2a =$ [[4]].
4. Karena $\sqrt{24} = 2\sqrt{6}$, akarnya $x = 2 + \frac{\sqrt6}{2}$ atau $x = 2 - \frac{\sqrt6}{2}$.
### Coba sendiri
Selesaikan $3x^2 - 10x + 3 = 0$. Tuliskan akar yang lebih besar.
jawab: 3
keliru: 18 | 18 baru pembilangnya. Bagi dengan $2a$, yaitu 6.
keliru: -3 | $b = -10$, jadi $-b$ positif.
bahas: Bagian dalam akarnya $100 - 36 = 64$. Jadi $x = \frac{10 + 8}{6} = 3$ atau $x = \frac{10 - 8}{6} = \frac13$.
:::

## Jebakan umum | Kesalahan saat memasukkan angka

:::jebakan
### Lupa bahwa −b berarti lawan dari b
salah: $b = -8$, jadi $-b = -8$
benar: $b = -8$, jadi $-b = 8$
### Hanya akarnya yang dibagi
salah: $x = -3 \pm \frac{\sqrt{29}}{2}$
benar: $x = \frac{-3 \pm \sqrt{29}}{2}$
Garis pecahannya memanjang di bawah seluruh pembilang.
:::

## Cek | Uji pemahamanmu

:::cek
Akar-akar $x^2 + 6x + 4 = 0$ adalah …

- [ ] $3 \pm \sqrt{5}$
- [ ] $-6 \pm 2\sqrt{5}$
- [ ] $-3 \pm \sqrt{13}$
- [x] $-3 \pm \sqrt{5}$

Petunjuk: Bagian dalam akarnya 20, dan $\sqrt{20} = 2\sqrt{5}$.
Pembahasan: $x = \frac{-6 \pm 2\sqrt{5}}{2} = -3 \pm \sqrt{5}$. Pilihan kedua lupa dibagi 2.
:::

:::cek
Persamaan $5x^2 + 2x = 4$ akan diselesaikan dengan rumus ABC. Nilai $c$ yang dipakai adalah …

- [ ] 4
- [x] $-4$
- [ ] 2
- [ ] 0

Petunjuk: Rumusnya berlaku kalau ruas kanannya nol.
Pembahasan: Pindahkan 4 ke ruas kiri: $5x^2 + 2x - 4 = 0$. Jadi $c = -4$.
:::

:::cek
Cara tercepat untuk menyelesaikan $4x^2 - 9x = 0$ adalah …

- [x] mengeluarkan faktor $x$, akarnya 0 dan $\frac94$
- [ ] membagi dengan $x$, akarnya hanya $\frac94$
- [ ] mengakarkan, akarnya $\frac32$ dan $-\frac32$
- [ ] rumus ABC, karena cara lain tidak bisa

Petunjuk: Kedua sukunya sama-sama punya $x$.
Pembahasan: $x(4x - 9) = 0$, jadi $x = 0$ atau $x = \frac94$. Membagi dengan $x$ menghilangkan akar 0.
:::
