---
judul: Momen Inersia
soal: 6, 13, 14 | 16 | 13, 14
ringkas: Makin jauh massanya dari poros, makin sulit benda diputar.
pola: sains
sampul: gambar/pejalan-tali.webp
skrip: rotasi
---

## Masalah | Tongkat sepanjang sembilan meter

![Pejalan tali menyeberangi lembah sambil membawa tongkat yang sangat panjang](gambar/pejalan-tali.webp)

Tahun 2013, seorang pejalan tali menyeberangi ngarai di dekat Grand Canyon. Ia membawa [tongkat sepanjang 9 m](https://csmonitor.com/Science/2013/0624/Grand-Canyon-tightrope-walk-What-was-that-huge-pole-for) yang massanya hampir 20 kg.

:::tanya
Kenapa tongkatnya harus sepanjang itu?
:::

## Tebak dulu | Dua tongkat yang sama berat

:::tebak dua-tongkat
Dua tongkat massanya sama. Beban tongkat pertama ada di kedua ujungnya, dan beban tongkat kedua ada di tengah. Kamu memegang bagian tengahnya, lalu memutarnya bolak-balik. Mana yang lebih sulit diputar?
- * yang bebannya di ujung
- yang bebannya di tengah
- sama saja, karena massanya sama
terbukti: Makin jauh massanya dari poros, makin sulit benda itu diputar.
meleset: Yang bebannya di ujung. Makin jauh massanya dari poros, makin sulit benda itu diputar.
:::

## Simulasi | Geser bebannya

:::alat inersia Empat beban yang berputar
Alat ini dilihat dari atas, dan massa lengannya diabaikan. Panah ungu adalah momen gayanya.
misi: seperempat | Geser bebannya saja, sampai percepatan sudutnya tinggal seperempat
misi: kembar | Temukan dua massa yang berbeda dengan momen inersia yang sama
misi: satu | Buat percepatan sudutnya tepat 1 rad/s²
:::

## Konsep dan contoh | Kelembaman saat berputar

:::rumus Momen inersia dan percepatan sudut
$$I = \Sigma m r^2$$

$$\Sigma \tau = I \alpha$$

$I$ momen inersia (kg m²), $r$ jarak massa ke poros, dan $\alpha$ percepatan sudut (rad/s²).
:::

**Momen inersia** adalah kelembaman benda untuk berputar. Perannya sama seperti massa pada gerak lurus.

| Gerak lurus | Gerak rotasi |
|---|---|
| $F = m a$ | $\tau = I \alpha$ |
| $v = v_0 + a t$ | $\omega = \omega_0 + \alpha t$ |
| $s = v_0 t + \tfrac{1}{2} a t^2$ | $\theta = \omega_0 t + \tfrac{1}{2} \alpha t^2$ |
| $v^2 = v_0^2 + 2as$ | $\omega^2 = \omega_0^2 + 2\alpha\theta$ |

:::svg gambar/bentuk-inersia.svg
latar: gambar/bentuk-inersia.webp
Massa $M$ dan jari-jari $R$ boleh sama, tetapi momen inersianya berbeda. Cincin paling sulit diputar, karena semua massanya ada di tepi.
:::

:::bertahap
### Dua beban di satu batang
Beban 4 kg berjarak 0,5 m dari poros, dan beban 1 kg berjarak 1 m. Massa batangnya diabaikan. Berapa momen inersianya?
1. Beban pertama: $4 \times 0{,}5^2$, yaitu 1 kg m².
2. Beban kedua: $1 \times 1^2$, juga 1 kg m². Lebih ringan, tetapi letaknya lebih jauh.
3. Jumlahnya 2 kg m².
### Batu gerinda
Batu gerinda berbentuk silinder pejal, massanya 2 kg dan jari-jarinya 0,1 m. Dari keadaan diam, motornya memberi momen gaya 0,06 N m.
1. Momen inersianya $\tfrac{1}{2} \times 2 \times 0{,}1^2 =$ [[0,01]] kg m².
2. Percepatan sudutnya $0{,}06 \div 0{,}01 =$ [[6]] rad/s².
3. Kecepatan sudutnya sesudah 4 s adalah $6 \times 4 =$ [[24]] rad/s.
### Roda sepeda
Roda sepeda dianggap cincin 1 kg berjari-jari 0,3 m. Tepinya ditarik dengan gaya 1,8 N yang menyinggung roda. Berapa percepatan sudutnya?
jawab: 6
satuan: rad/s²
keliru: 20 | Itu gaya dibagi momen inersia. Hitung momen gayanya dulu.
keliru: 12 | Itu untuk silinder pejal. Roda ini cincin, jadi pakai $MR^2$.
bahas: $I = 1 \times 0{,}3^2 = 0{,}09$ kg m² dan $\tau = 0{,}3 \times 1{,}8 = 0{,}54$ N m. Jadi $\alpha = 0{,}54 \div 0{,}09 = 6$ rad/s².
:::

:::info Catatan buku
Momen inersia bergantung pada **sebaran massa** terhadap poros, bukan hanya letak pusat massanya (halaman 85). Rumus terakhir di Tabel 3.5 (halaman 86) seharusnya dibagi $2\alpha$, bukan $2a$.
:::

## Di dunia nyata | Mengatur letak massa

:::nyata
### Pejalan tali
ikon: garis-bilangan
Tongkat panjang membuat momen inersianya besar. Tubuhnya miring lebih lambat, jadi ada waktu untuk kembali tegak.
### Roda gila
ikon: gir
Mesin mobil punya roda gila yang massanya terkumpul di tepi. Putaran mesin jadi tetap halus.
### Pelek ringan
ikon: putaran
Sepeda balap memakai pelek yang ringan, karena massa di tepi roda paling membuat roda sulit dipercepat.
:::

## Cek | Uji pemahamanmu

:::cek
Jarak semua beban ke poros dijadikan dua kali lipat, dan massanya tetap. Momen inersianya menjadi …

- [ ] tetap
- [ ] 2 kali
- [x] 4 kali
- [ ] 8 kali

Petunjuk: Jaraknya dikuadratkan.
Pembahasan: $I$ sebanding dengan $r^2$. Jaraknya 2 kali, jadi $I$ menjadi $2^2$ atau 4 kali.
:::

:::cek
Roda dengan momen inersia 0,5 kg m² diberi momen gaya 3 N m. Percepatan sudutnya …

- [ ] 1,5 rad/s²
- [x] 6 rad/s²
- [ ] 3,5 rad/s²
- [ ] 0,5 rad/s²

Petunjuk: Pakai $\tau = I\alpha$, seperti $F = ma$.
Pembahasan: $\alpha = 3 \div 0{,}5 = 6$ rad/s².
:::

:::cek
Cincin dan silinder pejal punya massa dan jari-jari yang sama, lalu diberi momen gaya yang sama. Yang lebih cepat berputar adalah …

- [ ] cincin, karena tengahnya kosong
- [ ] cincin, karena massanya di tepi
- [ ] sama cepat, karena massanya sama
- [x] silinder, karena momen inersianya lebih kecil

Petunjuk: Mana yang massanya lebih dekat ke poros?
Pembahasan: Sebagian massa silinder dekat dengan poros, jadi momen inersianya lebih kecil dan percepatan sudutnya lebih besar.
:::
