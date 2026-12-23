---
judul: Segitiga Setengah Persegi
soal: 5, 11
ringkas: Potong persegi menurut diagonalnya. Sisi miringnya selalu akar dua kali sisi siku-sikunya.
pola: matematika
sampul: gambar/buka-roti.webp
skrip: segitiga
---
## Teka-teki | Roti dipotong miring

![Roti tawar berbentuk persegi dipotong menurut diagonalnya di atas talenan](gambar/buka-roti.webp)

Roti ini berbentuk persegi dengan sisi 12 cm.

:::tebak potongan
Berapa kira-kira panjang garis potongnya?
- 12 cm, sama dengan sisi roti
- * 17 cm
- 24 cm, dua kali sisi roti
terbukti: Diagonalnya $\sqrt{12^2 + 12^2} = \sqrt{288}$, sekitar 17 cm.
meleset: Diagonal lebih panjang daripada satu sisi, tetapi lebih pendek daripada dua sisi. $\sqrt{12^2 + 12^2}$ sekitar 17 cm.
:::

## Cari polanya | Ubah ukuran perseginya

:::sim sim/persegi-sisi.html 640 Persegi pada sisi segitiga
Buat kedua sisi siku-sikunya sama panjang, misalnya 3 dan 3, lalu 4 dan 4. Bandingkan luas persegi besar dengan satu persegi kecil.
:::

Luas persegi di sisi miring selalu **dua kali** luas persegi di satu sisi siku-siku.

## Kenapa begitu | Setengah persegi

:::svg gambar/diagonal-persegi.svg
Diagonal membagi persegi menjadi dua segitiga siku-siku sama kaki.
:::

Sudut persegi 90° terbagi dua sama besar, jadi sudut lancipnya masing-masing 45°.

## Rumus dan syaratnya | Kalikan atau bagi dengan $\sqrt{2}$

:::rumus Segitiga 45°–45°–90°
$$a : a : c = 1 : 1 : \sqrt{2}$$
- $a$: kedua sisi siku-siku, sama panjang
- $c = a\sqrt{2}$: sisi miring, dengan $\sqrt{2} \approx 1,41$
:::

:::svg gambar/roda.svg
Roda Theodorus. Segitiga pertamanya siku-siku sama kaki.
:::

Setiap segitiga baru memakai sisi miring sebelumnya, dengan sisi luar 1. Sisi miringnya menjadi $\sqrt{3}$, $\sqrt{4}$, dan seterusnya.

:::info Catatan buku
Halaman 77 menyebut $AB$ sebagai sisi siku-siku dan juga sisi miring. Pada gambarnya sisi miringnya $AC$.
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Mencari sisi miring
Penggaris segitiga 45° punya dua sisi siku-siku sepanjang 8 cm. Berapa sisi miringnya?
1. Sisi siku-sikunya sama panjang, jadi kalikan dengan $\sqrt{2}$.
2. Sisi miringnya $8\sqrt{2}$ cm.
3. $8 \times 1,41 \approx 11,3$ cm.
### Mencari sisi siku-siku
Sisi miringnya $9\sqrt{2}$ cm. Berapa sisi siku-sikunya?
1. Kebalikan dari dikali $\sqrt{2}$ adalah **dibagi** $\sqrt{2}$.
2. $9\sqrt{2} : \sqrt{2} =$ [[9]] cm.
3. Periksa: $9^2 + 9^2 =$ [[162]], sama dengan kuadrat sisi miringnya.
### Giliranmu
Kain persegi dilipat menurut diagonalnya. Panjang lipatannya 20 cm. Berapa sisi kainnya? Pakai $\sqrt{2} \approx 1,41$ dan bulatkan satu angka di belakang koma.
jawab: 14,1
satuan: cm
keliru: 28,2 | Lipatan adalah sisi miring, jadi dibagi $\sqrt{2}$, bukan dikali.
keliru: 10 | Sisi persegi bukan setengah diagonalnya.
bahas: $\frac{20}{\sqrt{2}} = \frac{20\sqrt{2}}{2} = 10\sqrt{2} \approx 14,1$ cm.
:::

## Jebakan umum | Akar dua, bukan dua

:::jebakan
### Sisi miring dianggap dua kali
salah: Sisi siku-siku 7, jadi sisi miringnya 14
benar: Sisi siku-siku 7, jadi sisi miringnya $7\sqrt{2} \approx 9,9$
Dua kali berarti berjalan lewat dua sisinya, bukan memotong.
### Dipakai untuk semua segitiga siku-siku
salah: Sisi siku-siku 5 dan 6, jadi sisi miringnya $6\sqrt{2}$
benar: Sisi siku-siku 5 dan 6, jadi sisi miringnya $\sqrt{61}$
Perbandingan ini hanya untuk sisi siku-siku yang sama panjang.
:::

## Cek | Uji pemahamanmu

:::cek
Sisi siku-siku sebuah segitiga sama kaki siku-siku $\sqrt{18}$ cm. Panjang sisi miringnya …

- [ ] $\sqrt{20}$ cm
- [ ] $2\sqrt{18}$ cm
- [x] 6 cm
- [ ] 36 cm

Petunjuk: Kuadrat dari $\sqrt{18}$ adalah 18.
Pembahasan: $c^2 = 18 + 18 = 36$, jadi $c = 6$ cm.
:::

:::cek
Sebuah segitiga siku-siku punya sudut 45°. Pernyataan yang pasti benar adalah …

- [ ] Sisi miringnya bilangan bulat
- [ ] Sisi miringnya dua kali sisi siku-siku
- [ ] Ketiga sisinya sama panjang
- [x] Kedua sisi siku-sikunya sama panjang

Petunjuk: Berapa sudut yang ketiga?
Pembahasan: Sudut ketiganya $180° - 90° - 45° = 45°$. Dua sudutnya sama, jadi segitiganya sama kaki.
:::

:::cek
Sisi miring segitiga siku-siku sama kaki 14 cm. Luas segitiga itu …

- [ ] 98 cm²
- [x] 49 cm²
- [ ] 196 cm²
- [ ] $49\sqrt{2}$ cm²

Petunjuk: Dari $2a^2 = 14^2$, cari $a^2$. Tidak perlu mencari $a$.
Pembahasan: $2a^2 = 196$, jadi $a^2 = 98$. Luasnya $\frac{1}{2}a^2 = 49$ cm².
:::
