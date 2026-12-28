---
judul: Segi Empat Garis Singgung
soal: 14 | 19
ringkas: Kalau keempat sisinya menyentuh satu lingkaran, jumlah dua sisi yang berhadapan selalu sama.
pola: matematika
sampul: gambar/bingkai.webp
skrip: lingkaran
---

## Teka-teki | Sisi yang belum diukur

![Jam dinding bundar di dalam bingkai kayu segi empat yang miring. Jamnya menyentuh keempat sisi bingkai](gambar/bingkai.webp)

Jam ini menyentuh keempat sisi bingkainya. Sisi atasnya 52 cm, sisi kanannya 44 cm, dan sisi bawahnya 45 cm.

:::tebak sisi
Berapa panjang sisi kirinya?
- 47 cm, yaitu rata-ratanya
- * 53 cm
- Tidak bisa dihitung tanpa mengukur
terbukti: Atas dan bawah berjumlah 97 cm, begitu juga kiri dan kanan.
meleset: Atas dan bawah berjumlah 97 cm. Kiri dan kanan ternyata juga 97 cm, jadi sisi kirinya 53 cm.
:::

## Cari polanya | Miringkan bingkainya

:::alat bingkai Bingkai yang selalu menyentuh jam
Miringkan sisi-sisinya, lalu bandingkan kedua batang di bawah gambar.
misi: rata | Buat keempat sisinya sama panjang
misi: timpang | Buat satu sisi lebih dari dua kali sisi di depannya
:::

Kedua batang selalu sama panjang, karena tersusun dari empat warna yang sama.

## Kenapa begitu | Empat pasang ruas yang sama

:::svg gambar/empat-pasang.svg
Dua garis singgung dari sudut yang sama panjangnya sama.
:::

Dari setiap sudut bingkai ada dua garis singgung ke jam. Sebut panjangnya $a$, $b$, $c$, dan $d$. Kedua jumlah ini memakai keempatnya, hanya urutannya berbeda.

$$AB + CD = (a + b) + (c + d)$$
$$BC + DA = (b + c) + (d + a)$$

## Rumus dan syaratnya | Teorema Pitot

:::rumus Segi empat garis singgung
Kalau keempat sisi $ABCD$ menyinggung satu lingkaran di dalamnya, maka

$$AB + CD = BC + DA$$
:::

Persegi dan belah ketupat selalu punya lingkaran seperti itu. Persegi panjang yang bukan persegi tidak punya, karena $p + p \neq l + l$.

:::info Catatan buku
Halaman 204 nomor 9 menulis "AB, AC dan AC" sebagai garis-garis singgung. Yang dimaksud ketiga sisi segitiga, yaitu $AB$, $BC$, dan $AC$.
:::

## Contoh bertahap | Pasangkan yang berhadapan

:::bertahap
### Mencari sisi keempat
Keempat sisi $ABCD$ menyinggung satu lingkaran. $AB = 11$ cm, $BC = 6$ cm, dan $CD = 9$ cm. Berapa $DA$?
1. $AB + CD = 11 + 9 = 20$ cm
2. $BC + DA$ juga 20 cm.
3. $DA = 20 - 6 = 14$ cm
### Trapesium sama kaki
Trapesium sama kaki menyinggung lingkaran di dalamnya. Sisi sejajarnya 8 cm dan 18 cm.
1. Jumlah kedua kakinya $8 + 18 =$ [[26]] cm, jadi satu kakinya [[13]] cm.
2. Alasnya lebih panjang 10 cm, jadi di tiap ujung lebihnya [[5]] cm.
3. Tingginya $\sqrt{13^2 - 5^2} = 12$ cm, dan itu diameter lingkarannya. Jari-jarinya [[6]] cm.
### Keliling dari dua sisi
Keempat sisi $KLMN$ menyinggung satu lingkaran. $KL = 17$ cm dan $MN = 15$ cm. Berapa keliling $KLMN$?
jawab: 64
satuan: cm
keliru: 32 | Itu baru jumlah dua sisi. Dua sisi lainnya juga berjumlah 32 cm.
bahas: $KL + MN = 32$ cm, dan $LM + NK$ juga 32 cm. Kelilingnya $2 \times 32 = 64$ cm.
:::

## Jebakan umum | Berhadapan, bukan bersebelahan

:::jebakan
### Menjumlahkan sisi yang bersebelahan
salah: $AB + BC = CD + DA$
benar: $AB + CD = BC + DA$
Jumlahkan sisi yang tidak bersentuhan.
### Dipakai di sembarang segi empat
salah: Berlaku juga untuk persegi panjang bersisi 4 cm dan 6 cm
benar: $4 + 4 \neq 6 + 6$, jadi tidak ada lingkaran yang menyentuh keempat sisinya
:::

## Cek | Uji pemahamanmu

:::cek
Keempat sisi $PQRS$ menyinggung satu lingkaran. $PQ = 13$ cm, $QR = 10$ cm, dan $RS = 12$ cm. Panjang $SP$ adalah …

- [ ] 9 cm
- [ ] 11 cm
- [x] 15 cm
- [ ] 35 cm

Petunjuk: $PQ$ berhadapan dengan $RS$.
Pembahasan: $PQ + RS = 25$ cm, jadi $SP = 25 - 10 = 15$ cm. Angka 11 muncul kalau yang dipasangkan $PQ$ dan $QR$.
:::

:::cek
Bangun yang **pasti** punya lingkaran yang menyinggung keempat sisinya adalah …

- [x] belah ketupat
- [ ] persegi panjang
- [ ] jajargenjang
- [ ] trapesium siku-siku

Petunjuk: Bandingkan jumlah sisi yang berhadapan.
Pembahasan: Keempat sisi belah ketupat sama panjang, jadi kedua jumlahnya pasti sama. Pada persegi panjang dan jajargenjang, itu hanya terjadi kalau semua sisinya sama.
:::

:::cek
Keempat sisi sebuah segi empat menyinggung satu lingkaran. Kelilingnya 54 cm dan salah satu sisinya 12 cm. Panjang sisi di depannya …

- [ ] 12 cm
- [ ] 42 cm
- [ ] 27 cm
- [x] 15 cm

Petunjuk: Dua sisi yang berhadapan berjumlah setengah keliling.
Pembahasan: Setengah kelilingnya 27 cm, jadi sisi di depannya $27 - 12 = 15$ cm.
:::
