---
judul: Garis Singgung Lingkaran
soal: 3, 7, 17 | 13
ringkas: Garis yang hanya menyentuh lingkaran di satu titik selalu tegak lurus dengan jari-jari di titik itu.
pola: matematika
sampul: gambar/mercusuar.webp
skrip: lingkaran
---

## Teka-teki | Sejauh apa cakrawala?

![Mercusuar bergaris merah putih di ujung tanjung. Sebuah kapal layar tampak di dekat garis cakrawala](gambar/mercusuar.webp)

Lampu mercusuar ini 50 meter di atas laut. Sejauh mata memandang, laut berakhir di garis cakrawala.

:::tebak cakrawala
Berapa kira-kira jarak lampu itu ke cakrawala?
- 5 km
- * 25 km
- 250 km
terbukti: Tinggi dan jari-jari Bumi sudah cukup untuk menghitungnya.
meleset: Jaraknya kira-kira 25 km. Kamu bisa menghitungnya sendiri di pelajaran ini.
:::

## Cari polanya | Putar garis di satu titik

:::alat putar-garis Garis yang diputar di T
Titik $T$ tetap di tepi roda. Putar garisnya perlahan.
misi: satu | Buat garisnya hanya menyentuh roda di satu titik
misi: sepuluh | Buat kedua titik temunya berjarak 10 cm
:::

Garis yang menyentuh di satu titik disebut **garis singgung**, dan $T$ **titik singgungnya**. Garis yang memotong di dua titik disebut **garis potong**.

## Kenapa begitu | T titik terdekat dari pusat

:::svg gambar/titik-terdekat.svg
Semua titik lain di garis $g$ berada di luar lingkaran.
:::

Titik di luar lingkaran berjarak lebih dari $r$ ke pusat. Jadi $T$ titik terdekat di garis itu. Jarak terdekat dari sebuah titik ke garis selalu tegak lurus.

## Rumus dan syaratnya | Siku-siku di titik singgung

:::rumus Garis singgung di titik T
$$OT \perp PT$$
$$PT^2 = OP^2 - r^2$$

$P$ titik di luar lingkaran. Siku-sikunya di $T$, jadi sisi miringnya selalu $OP$.
:::

Garis pandang ke cakrawala juga garis singgung, yaitu garis singgung Bumi. [Jari-jari Bumi rata-rata 6.371 km](https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html).

:::alat cakrawala Naik lebih tinggi, melihat lebih jauh
Jaraknya dihitung dengan rumus di atas. Pembiasan cahaya di udara diabaikan.
misi: sepuluh | Cari tinggi mata dengan cakrawala paling dekat dengan 10 km
misi: duapuluh | Buat jaraknya kira-kira 20 km, lalu bandingkan tingginya
:::

Supaya jaraknya dua kali, tingginya harus kira-kira empat kali.

## Contoh bertahap | Cari sisi miringnya

:::bertahap
### Panjang garis singgung
Dari titik $P$ ditarik garis singgung $PT$ ke lingkaran berpusat $O$ dan berjari-jari 9 cm. Kalau $OP = 41$ cm, berapa $PT$?
1. $OT \perp PT$, jadi $OP$ sisi miringnya.
2. $PT^2 = 41^2 - 9^2 = 1.600$
3. $PT = 40$ cm
### Jarak ke cakrawala
Mata berada 80 m di atas laut, atau $h = 0,08$ km. Ambil $R = 6.371$ km.
1. $d^2 = (R + h)^2 - R^2 = 2Rh + h^2$
2. $h^2$ sangat kecil dan boleh diabaikan. Jadi $d^2 \approx 2 \times 6.371 \times 0,08 =$ [[1019,36|1.019,36|1019,4|1019]].
3. $d \approx$ [[31,9|32|31,93]] km
### Berdiri di dekat kolam
Kolam bundar berjari-jari 1,5 m, dan kamu berdiri 1 m dari tepinya. Berapa panjang garis singgung dari tempatmu ke kolam?
jawab: 2
satuan: m
keliru: 1 | Itu jarak terdekat ke tepi. Cari dulu jarakmu ke pusat kolam.
keliru: 1,8 | Jarakmu ke pusat adalah sisi miring, jadi kuadratnya dikurangkan.
bahas: Jarak ke pusat $1,5 + 1 = 2,5$ m, jadi panjangnya $\sqrt{2,5^2 - 1,5^2} = 2$ m.
:::

## Jebakan umum | Sisi miring yang tertukar

:::jebakan
### Kuadratnya dijumlahkan
salah: $PT^2 = OP^2 + r^2$
benar: $PT^2 = OP^2 - r^2$
$OP$ di seberang siku-siku, jadi $OP$ sisi terpanjang.
### Jarak ke tepi dikira jarak ke pusat
salah: Berdiri 1 m dari tepi, jadi $OP = 1$ m
benar: $OP = r + 1$ m
:::

## Cek | Uji pemahamanmu

:::cek
Garis $PT$ menyinggung lingkaran berpusat $O$ di $T$. Kalau $OP = 17$ cm dan jari-jarinya 8 cm, panjang $PT$ adalah …

- [ ] 9 cm
- [ ] 25 cm
- [ ] 18,8 cm
- [x] 15 cm

Petunjuk: Segitiga $OTP$ siku-siku di $T$.
Pembahasan: $\sqrt{17^2 - 8^2} = 15$ cm. Panjang 18,8 cm melebihi $OP$, padahal $OP$ sisi miringnya.
:::

:::cek
Garis $PT$ menyinggung lingkaran berpusat $O$ di $T$, dan $\angle OPT = 28^\circ$. Besar $\angle POT$ adalah …

- [ ] $28^\circ$
- [x] $62^\circ$
- [ ] $90^\circ$
- [ ] $152^\circ$

Petunjuk: Sudut mana yang siku-siku?
Pembahasan: $\angle OTP = 90^\circ$, jadi sisanya $90^\circ - 28^\circ = 62^\circ$.
:::

:::cek
Panjang garis singgung dari $P$ ke sebuah lingkaran 35 cm, dan jari-jari lingkaran itu 12 cm. Jarak $P$ ke pusatnya …

- [ ] 47 cm
- [ ] 32,9 cm
- [x] 37 cm
- [ ] 23 cm

Petunjuk: Yang dicari sisi miringnya.
Pembahasan: $\sqrt{35^2 + 12^2} = 37$ cm. Kali ini kuadratnya dijumlahkan karena yang dicari sisi miring.
:::
