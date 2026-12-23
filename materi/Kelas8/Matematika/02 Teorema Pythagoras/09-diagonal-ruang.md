---
judul: Diagonal Ruang
soal: 16
ringkas: Payung yang lebih panjang daripada kardusnya kadang tetap muat. Pakai Teorema Pythagoras dua kali.
pola: matematika
sampul: gambar/buka-kardus.webp
skrip: segitiga
---
## Teka-teki | Muat atau tidak?

![Kardus terbuka dan payung yang tergeletak di lantai](gambar/buka-kardus.webp)

Misalkan kardusnya $60 \times 40 \times 30$ cm. Payungnya lurus, sepanjang 75 cm.

:::tebak muat
Bisakah payung itu masuk seluruhnya dan kardusnya ditutup?
- Tidak bisa, karena 75 cm lebih panjang daripada semua sisi kardus
- Bisa, kalau direbahkan miring di alas kardus
- * Bisa, kalau miring dari pojok bawah ke pojok atas di seberangnya
terbukti: Diagonal alasnya hanya sekitar 72 cm. Dari pojok bawah ke pojok atas di seberangnya sekitar 78 cm.
meleset: Diagonal alasnya sekitar 72 cm, masih kurang. Dari pojok bawah ke pojok atas di seberangnya sekitar 78 cm, jadi muat.
:::

Tebal payung diabaikan supaya hitungannya sederhana.

## Cari polanya | Dua segitiga di dalam kotak

:::alat kotak Kotak tembus pandang
Putar kotaknya dan ubah ukurannya. Garis biru adalah diagonal ruang.
misi: bulat | Buat diagonal ruang yang panjangnya bilangan bulat
misi: sebelas | Buat kotak yang diagonal ruangnya tepat 11 dm
:::

## Kenapa begitu | Pythagoras dipakai dua kali

:::svg gambar/dua-segitiga.svg
Segitiga pertama ada di alas. Diagonal alas lalu menjadi salah satu sisi segitiga kedua.
:::

1. Di alas: $d^2 = p^2 + l^2$.
2. Rusuk tegak selalu tegak lurus dengan alas, jadi $D^2 = d^2 + t^2$.

Gabungkan keduanya, dan $d$ tidak perlu diakarkan dulu.

## Rumus dan syaratnya | Tiga kuadrat dijumlahkan

:::rumus Diagonal ruang balok
$$D = \sqrt{p^2 + l^2 + t^2}$$
- $p$, $l$, $t$: panjang, lebar, dan tinggi
- Untuk kubus dengan rusuk $s$: $D = s\sqrt{3}$
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Kotak kecil
Balok berukuran $6 \times 3 \times 2$ cm. Berapa diagonal ruangnya?
1. $D^2 = 6^2 + 3^2 + 2^2 = 36 + 9 + 4 = 49$
2. $D = 7$ cm.
### Lewat diagonal alas
Balok berukuran $8 \times 4 \times 1$ dm.
1. Kuadrat diagonal alasnya $8^2 + 4^2 =$ [[80]]
2. Ditambah kuadrat tingginya menjadi [[81]]
3. Diagonal ruangnya [[9]] dm.
### Giliranmu
Berapa panjang tongkat lurus paling panjang yang muat di dalam peti berukuran $12 \times 4 \times 3$ dm?
jawab: 13
satuan: dm
keliru: 19 | Itu jumlah ketiga ukurannya. Jumlahkan kuadratnya.
keliru: 12,65 | Itu diagonal alasnya. Tingginya belum ikut dihitung.
keliru: 169 | Ambil akarnya.
bahas: $\sqrt{144 + 16 + 9} = \sqrt{169} = 13$ dm.
:::

## Jebakan umum | Diagonal yang mana?

:::jebakan
### Berhenti di diagonal alas
salah: Diagonal ruang kubus dengan rusuk 7 adalah $7\sqrt{2}$
benar: Diagonal ruang kubus dengan rusuk 7 adalah $7\sqrt{3}$
$7\sqrt{2}$ adalah diagonal sisinya, yang masih berada di satu bidang.
### Mengakarkan satu per satu
salah: $\sqrt{36 + 9 + 4} = 6 + 3 + 2$
benar: $\sqrt{36 + 9 + 4} = \sqrt{49} = 7$
Jumlahkan semua kuadratnya dulu.
:::

## Cek | Uji pemahamanmu

:::cek
Rusuk sebuah kubus 5 cm. Panjang diagonal ruangnya …

- [ ] 15 cm
- [ ] $5\sqrt{2}$ cm
- [x] $5\sqrt{3}$ cm
- [ ] $3\sqrt{5}$ cm

Petunjuk: Jumlahkan tiga kuadrat yang sama.
Pembahasan: $\sqrt{25 + 25 + 25} = \sqrt{75} = 5\sqrt{3}$ cm.
:::

:::cek
Kotak berukuran $10 \times 10 \times 5$ cm. Mana yang muat lurus di dalamnya, kalau tebalnya diabaikan?

- [ ] Sedotan 16 cm
- [x] Pensil 14,5 cm
- [ ] Sumpit 20 cm
- [ ] Penggaris 25 cm

Petunjuk: Hitung diagonal ruangnya.
Pembahasan: $\sqrt{100 + 100 + 25} = \sqrt{225} = 15$ cm. Hanya yang panjangnya paling banyak 15 cm yang muat.
:::

:::cek
Diagonal ruang sebuah balok 25 cm dan diagonal alasnya 24 cm. Tinggi balok itu …

- [x] 7 cm
- [ ] 1 cm
- [ ] 49 cm
- [ ] $\sqrt{1.201}$ cm

Petunjuk: Diagonal ruang adalah sisi miringnya.
Pembahasan: $t = \sqrt{25^2 - 24^2} = \sqrt{625 - 576} = \sqrt{49} = 7$ cm.
:::
