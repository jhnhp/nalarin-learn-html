---
judul: Pangkat Pecahan
soal: 3
ringkas: Dari 1 ke 4 dalam dua lompatan yang sama. Batu di tengahnya memberi arti pada pangkat setengah.
pola: matematika
sampul: gambar/batu-pijakan.webp
skrip: pangkat
---

## Teka-teki | Batu di tengah

![Tiga batu pijakan di kolam: batu bertuliskan 1, tanda tanya, dan 4](gambar/batu-pijakan.webp)

Batu pertama bernilai $4^0 = 1$, dan batu ketiga $4^1 = 4$. Dari batu ke batu, nilainya selalu dikali bilangan yang sama.

:::tanya
Berapa nilai batu tengah, dan pangkat berapa yang cocok untuknya?
:::

:::tebak batu
Nilai batu tengah adalah …
- 2,5, karena tepat di tengah 1 dan 4
- * 2, karena dikali dua, lalu dikali dua lagi
- 3, karena ditambah satu dari 2
terbukti: Benar. $1 \times 2 = 2$, lalu $2 \times 2 = 4$.
meleset: Lompatannya mengalikan, bukan menambah. Yang cocok 2, karena $2 \times 2 = 4$.
:::

## Cari polanya | Lompatan yang sama besar

:::alat setengah Cari pengalinya
Mulai dari 1. Atur pengalinya sampai lompatan terakhir mendarat di bendera.
misi: satu | Sampai di 9 dengan dua lompatan
misi: dua | Sampai di 8 dengan tiga lompatan
misi: tiga | Sampai di 2 dengan dua lompatan
:::

## Kenapa begitu | Setengah tambah setengah

Kalau batu tengah ditulis $4^{\frac12}$, sifat perkalian tetap berlaku:

$$4^{\frac12} \times 4^{\frac12} = 4^{\frac12 + \frac12} = 4^1$$

Bilangan yang dikalikan dirinya sendiri menjadi 4 adalah $\sqrt4 = 2$. Jadi **pangkat setengah adalah akar kuadrat**, dan pangkat sepertiga adalah akar pangkat tiga.

## Rumus dan syaratnya | Penyebut menjadi akar

:::rumus Pangkat pecahan
$$a^{\frac1n} = \sqrt[n]{a} \qquad a^{\frac{m}{n}} = \left(\sqrt[n]{a}\right)^m$$

Berlaku untuk $a > 0$. Penyebutnya menjadi akar, pembilangnya tetap pangkat.
:::

Akarkan dulu, baru pangkatkan, supaya bilangannya tetap kecil.

## Contoh bertahap | Akar dulu, lalu pangkat

:::bertahap
### Penyebut 3
Hitung $8^{\frac23}$.
1. Penyebutnya 3, jadi cari akar pangkat tiganya: $\sqrt[3]{8} = 2$.
2. Pembilangnya 2, jadi kuadratkan: $2^2 = 4$.
### Penyebut 2
Hitung $25^{\frac32}$.
1. Akar kuadrat dari 25 adalah [[5]].
2. Pangkatkan [[3]], hasilnya [[125]].
### Pangkatnya negatif
Hitung $32^{-\frac25}$. Tulis dalam bentuk desimal.
jawab: 0,25
keliru: 4 | Tanda minusnya belum dipakai. Hasilnya dibalik.
keliru: -4 | Minus di pangkat berarti dibalik, bukan menjadi negatif.
bahas: $\sqrt[5]{32} = 2$, lalu $2^{-2} = \frac14 = 0,25$.
:::

:::nyata
### Not di papan tuts
ikon: eksponen
Nada C yang lebih tinggi satu oktaf bergetar dua kali lebih cepat, dan di antaranya ada 12 langkah yang sama. Jadi setiap langkah mengalikan frekuensinya dengan $2^{\frac{1}{12}}$, kira-kira 1,06.
:::

## Jebakan umum | Pecahan di pangkat

:::jebakan
### Dikira perkalian
salah: $9^{\frac12} = 4,5$
benar: $9^{\frac12} = 3$
Setengah di pangkat bukan berarti dibagi dua.
### Pembilang dan penyebut tertukar
salah: $8^{\frac23} = \left(\sqrt8\right)^3$
benar: $8^{\frac23} = \left(\sqrt[3]{8}\right)^2$
:::

## Cek | Uji pemahamanmu

:::cek
Nilai $27^{\frac23}$ adalah …

- [ ] 6
- [ ] 18
- [ ] 81
- [x] 9

Petunjuk: Cari akar pangkat tiga dari 27 dulu.
Pembahasan: $\sqrt[3]{27} = 3$, lalu $3^2 = 9$.
:::

:::cek
Bentuk $\sqrt[5]{x^2}$ sama dengan …

- [x] $x^{\frac25}$
- [ ] $x^{\frac52}$
- [ ] $x^{10}$
- [ ] $x^{-3}$

Petunjuk: Angka di akar menjadi penyebut.
Pembahasan: Akarnya pangkat lima, jadi penyebutnya 5. Pangkat di dalamnya 2, jadi pembilangnya 2.
:::

:::cek
Bentuk sederhana $x^{\frac12} \times x^{\frac14}$ adalah …

- [ ] $x^{\frac18}$
- [ ] $x^{\frac26}$
- [x] $x^{\frac34}$
- [ ] $x^2$

Petunjuk: Samakan penyebutnya, lalu jumlahkan.
Pembahasan: $\frac12 + \frac14 = \frac34$. Sifat pangkat bulat juga berlaku untuk pangkat pecahan.
:::
