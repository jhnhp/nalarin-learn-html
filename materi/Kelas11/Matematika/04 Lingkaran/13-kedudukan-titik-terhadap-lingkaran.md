---
judul: Titik, Garis, dan Lingkaran
soal: | 5, 10, 17, 18 | 5, 6
ringkas: Bandingkan satu jarak dengan jari-jarinya, dan kedudukan titik atau garis langsung ketahuan.
pola: matematika
sampul: gambar/jalan.webp
skrip: lingkaran
lama: kedudukan-garis-terhadap-lingkaran
---

## Teka-teki | Ada sinyal di jalan ini?

![Jalan lurus dengan sebuah mobil merah. Di belakangnya menara sinyal, dan jangkauannya ditandai lingkaran biru di tanah](gambar/jalan.webp)

Lingkaran biru menandai jangkauan menara. Jalan ini lurus dan sangat panjang.

:::tebak jalan
Apa yang menentukan ada tidaknya sinyal di jalan itu?
- Panjang jalannya
- Arah jalannya
- * Jarak terdekatnya ke menara
terbukti: Titik terdekatnya yang pertama mendapat sinyal.
meleset: Yang menentukan jarak terdekatnya. Kalau titik terdekat saja di luar jangkauan, titik lain pasti lebih jauh.
:::

## Cari polanya | Mulai dari titik, lalu garis

:::alat rumah Rumah mana yang terjangkau?
Hitung dulu, lalu petanya muncul.
misi: habis | Periksa keenam rumah
misi: bersih | Periksa keenam rumah tanpa salah
:::

:::alat jalan Geser jalannya
Menaranya di titik asal, dan jangkauannya 6 km.
misi: satu | Buat jalannya menyentuh lingkaran di satu titik
misi: nol | Buat jalannya tanpa sinyal sama sekali
misi: pusat | Buat jalannya lewat tepat di menara
:::

## Kenapa begitu | Satu jarak sudah cukup

:::svg gambar/tiga-garis.svg
Garis putus-putus jarak terdekat dari pusat ke tiap garis.
:::

Titik terdekat di garis selalu yang tegak lurus dari pusat. Semua titik lainnya lebih jauh, jadi cukup bandingkan satu jarak itu dengan $r$.

## Rumus dan syaratnya | Bandingkan dengan jari-jari

Untuk titik, masukkan koordinatnya ke ruas kiri persamaan lingkaran, lalu bandingkan dengan $r^2$. Untuk garis, hitung jaraknya ke pusat.

:::rumus Jarak pusat ke garis
$$d = \frac{|Ap + Bq + C|}{\sqrt{A^2 + B^2}}$$

Pusatnya $(p, q)$, dan garisnya ditulis $Ax + By + C = 0$.
:::

| Kedudukan garis | Syarat | Titik temu |
|---|---|:--:|
| Memotong | $d < r$ | 2 |
| Menyinggung | $d = r$ | 1 |
| Tidak bertemu | $d > r$ | 0 |

## Contoh bertahap | Hitung, lalu bandingkan

:::bertahap
### Kedudukan titik
Di mana letak $(5, 1)$ terhadap lingkaran $(x - 2)^2 + (y + 3)^2 = 20$?
1. Masukkan koordinatnya: $(5 - 2)^2 + (1 + 3)^2 = 25$.
2. Bandingkan: $25 > 20$.
3. Titik itu di luar lingkaran.
### Kedudukan garis
Bagaimana kedudukan garis $5x + 12y = 65$ terhadap lingkaran $x^2 + y^2 = 25$?
1. $\sqrt{5^2 + 12^2} =$ [[13]]
2. Jarak pusat ke garisnya $65 : 13 =$ [[5]].
3. Jari-jarinya [[5]] juga, jadi garis itu menyinggung lingkaran.
### Panjang tali busurnya
Garis $3x - 4y = 30$ memotong lingkaran $x^2 + y^2 = 100$ dan membentuk tali busur. Berapa panjangnya?
jawab: 16
keliru: 8 | Itu baru setengah tali busurnya.
keliru: 6 | Itu jarak pusat ke garisnya. Pakai untuk mencari tali busurnya.
bahas: $d = 30 : 5 = 6$, jadi setengah tali busurnya $\sqrt{100 - 36} = 8$. Panjangnya $2 \times 8 = 16$.
:::

## Jebakan umum | Bandingkan yang setara

:::jebakan
### Ruas kiri dibandingkan dengan jari-jari
salah: Untuk $x^2 + y^2 = 25$, titik $(3, 4)$ di luar karena 25 lebih dari 5
benar: Bandingkan dengan $r^2$. Hasilnya $25 = 25$, jadi titiknya tepat pada lingkaran
### Pusatnya tidak dimasukkan
salah: $d$ selalu $\frac{|C|}{\sqrt{A^2 + B^2}}$
benar: Itu hanya untuk pusat di titik asal
:::

## Cek | Uji pemahamanmu

:::cek
Titik yang berada di dalam lingkaran $x^2 + y^2 = 30$ adalah …

- [x] $(3, 4)$
- [ ] $(5, 3)$
- [ ] $(-4, 4)$
- [ ] $(0, -6)$

Petunjuk: Hitung $x^2 + y^2$ untuk setiap titik.
Pembahasan: $3^2 + 4^2 = 25$, dan $25 < 30$. Tiga titik lainnya menghasilkan 34, 32, dan 36.
:::

:::cek
Garis $y = 10$ dan lingkaran $(x - 3)^2 + (y - 4)^2 = 36$ …

- [ ] berpotongan di dua titik
- [ ] tidak bertemu
- [ ] bertemu di pusat lingkaran
- [x] bersinggungan

Petunjuk: Garisnya mendatar, jadi jaraknya cukup dilihat dari $y$.
Pembahasan: Pusatnya $(3, 4)$, jadi jaraknya $10 - 4 = 6$. Jari-jarinya juga 6.
:::

:::cek
Garis $x + y = k$ dengan $k$ positif menyinggung lingkaran $x^2 + y^2 = 8$. Nilai $k$ adalah …

- [ ] 2
- [x] 4
- [ ] 8
- [ ] 16

Petunjuk: Jarak titik asal ke garis itu $\frac{k}{\sqrt{2}}$.
Pembahasan: $\frac{k}{\sqrt{2}} = \sqrt{8}$, jadi $k = \sqrt{16} = 4$.
:::
