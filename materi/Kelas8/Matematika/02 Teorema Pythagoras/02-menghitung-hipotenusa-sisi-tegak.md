---
judul: Mencari Sisi yang Belum Diketahui
soal: 2, 14
ringkas: Temukan dulu sisi miringnya. Setelah itu baru tahu, kuadratnya dijumlahkan atau dikurangkan.
pola: matematika
sampul: gambar/buka-segitiga.webp
skrip: segitiga
---
## Teka-teki | Segitiga yang diputar-putar

![Tiga segitiga siku-siku dari kayu, masing-masing menghadap ke arah yang berbeda](gambar/buka-segitiga.webp)

Tanda putih menunjukkan sudut siku-siku. Ketiganya diputar ke arah yang berbeda.

:::tebak letak
Bagaimana cara paling aman menemukan sisi miringnya?
- Cari sisi yang letaknya serong di gambar
- * Cari sisi di depan sudut siku-siku
- Cari sisi yang paling bawah
terbukti: Letak sudut siku-siku tidak berubah walau segitiganya diputar. Sisi yang tampak serong bisa saja sisi siku-siku.
meleset: Kalau segitiganya diputar, sisi yang serong atau di bawah ikut berganti. Yang tetap adalah sisi di depan sudut siku-siku.
:::

## Cari polanya | Tekan sisi miringnya

:::alat putar Tiga segitiga
Tekan sisi yang menurutmu sisi miring. Putar segitiganya kalau perlu.
misi: tiga | Temukan sisi miring ketiga segitiga
:::

## Kenapa begitu | Sisi miring selalu yang terpanjang

:::svg gambar/nama-sisi.svg
Dua sisi mengapit sudut siku-siku. Sisi ketiga ada di depannya.
:::

Kuadrat sisi miring adalah jumlah dua kuadrat lainnya, jadi pasti lebih besar daripada masing-masing. Maka kalau yang dicari sisi siku-siku, kuadratnya **dikurangkan** dari kuadrat sisi miring.

## Rumus dan syaratnya | Jumlahkan atau kurangkan

:::rumus Mencari satu sisi
$$c = \sqrt{a^2 + b^2} \qquad a = \sqrt{c^2 - b^2}$$
- $c$: sisi miring (hipotenusa)
- $a$, $b$: sisi siku-siku
:::

| Yang dicari | Kuadratnya |
|---|---|
| Sisi miring | dijumlahkan |
| Sisi siku-siku | kuadrat terbesar dikurangi yang diketahui |

Hasilnya tidak harus bilangan bulat. $\sqrt{50}$ boleh ditulis $5\sqrt{2}$ atau sekitar 7,1.

:::info Catatan buku
Halaman 51 menyebut sisi di depan sudut siku-siku sebagai "sisi $C$". Pada gambarnya, $C$ adalah nama titik sudut. Sisi miringnya $AC$.
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Mencari sisi miring
gambar: gambar/cari-miring.svg
Sisi siku-sikunya 12 cm dan 16 cm. Berapa panjang sisi miringnya?
1. Yang dicari ada di depan sudut siku-siku, jadi kuadratnya dijumlahkan.
2. $c^2 = 12^2 + 16^2 = 144 + 256 = 400$
3. $c = \sqrt{400} = 20$ cm.
### Mencari sisi siku-siku
gambar: gambar/cari-tegak.svg
Sisi miringnya 26 cm dan satu sisi siku-sikunya 24 cm. Berapa sisi yang lain?
1. Kuadrat sisi miring: $26^2 =$ [[676]]
2. Kuadrat sisi yang diketahui: $24^2 =$ [[576]]
3. Selisihnya: $a^2 =$ [[100]]
4. Jadi $a =$ [[10]] cm.
### Giliranmu
Sisi miring sebuah segitiga siku-siku 25 cm. Salah satu sisi siku-sikunya 7 cm. Berapa panjang sisi yang lain?
jawab: 24
satuan: cm
keliru: 18 | Yang dikurangkan adalah kuadratnya, bukan panjangnya.
keliru: 576 | Itu baru kuadratnya. Ambil akarnya.
keliru: 25,96 | Kamu menjumlahkan. Sisi miringnya sudah diketahui, jadi kuadratnya dikurangkan.
bahas: $\sqrt{25^2 - 7^2} = \sqrt{625 - 49} = \sqrt{576} = 24$ cm.
:::

## Jebakan umum | Periksa sebelum menghitung

:::jebakan
### Langsung menjumlahkan
salah: Sisi miring 15 dan sisi siku-siku 9, jadi sisi lainnya $\sqrt{225 + 81}$
benar: Sisi lainnya $\sqrt{225 - 81} = 12$
Sisi siku-siku tidak mungkin lebih panjang daripada sisi miring. Pakai ini untuk memeriksa hasilmu.
### Mengkuadratkan sebagian
salah: $(3x)^2 = 3x^2$
benar: $(3x)^2 = 9x^2$
Kalau panjang sisinya memuat huruf, angka di depannya ikut dikuadratkan.
:::

## Cek | Uji pemahamanmu

:::cek
Segitiga $PQR$ siku-siku di $Q$. Persamaan yang benar adalah …

- [ ] $PQ^2 = PR^2 + QR^2$
- [ ] $QR^2 = PQ^2 + PR^2$
- [x] $PR^2 = PQ^2 + QR^2$
- [ ] $PR = PQ + QR$

Petunjuk: Sisi mana yang tidak menyentuh titik $Q$?
Pembahasan: Sisi di depan $Q$ adalah $PR$, jadi $PR$ sisi miringnya.
:::

:::cek
Sisi siku-siku sebuah segitiga 5 cm dan 7 cm. Panjang sisi miringnya …

- [ ] 12 cm
- [ ] $\sqrt{24}$ cm
- [ ] 74 cm
- [x] $\sqrt{74}$ cm

Petunjuk: Jumlahkan kuadratnya, lalu akarkan.
Pembahasan: $5^2 + 7^2 = 25 + 49 = 74$, jadi panjangnya $\sqrt{74}$ cm, sekitar 8,6 cm.
:::

:::cek
Sisi siku-siku sebuah segitiga $3x$ cm dan 8 cm, sedangkan sisi miringnya 10 cm. Nilai $x$ adalah …

- [ ] 6
- [x] 2
- [ ] 12
- [ ] 4

Petunjuk: Cari dulu panjang sisi $3x$.
Pembahasan: $(3x)^2 = 100 - 64 = 36$, jadi $3x = 6$ dan $x = 2$.
:::
