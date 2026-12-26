---
judul: Menyeberang Sungai
soal: 7 | 17, 18 | 20
ringkas: Arus menggeser perahu ke hilir, tetapi tidak mengubah waktu menyeberangnya. Vektor kecepatan menjelaskan keduanya.
pola: sains
sampul: gambar/menyeberang.webp
skrip: kinematika
---

## Masalah | Selalu tiba di hilir

![Perahu bermotor menjauh dari dermaga di dekat kita. Haluannya lurus ke seberang, tetapi letaknya sudah jauh di kanan dermaga tujuan](gambar/menyeberang.webp)

Haluan (moncong) perahu ini lurus ke dermaga seberang, tetapi arus sungai terus membawanya ke samping.

:::tebak arus-deras
Lain hari arusnya lebih deras. Haluan dan kelajuan perahunya sama seperti tadi. Waktu menyeberangnya …
- lebih lama, karena lintasannya lebih panjang
- lebih singkat, karena perahunya terdorong arus
- * tetap sama
terbukti: Arus hanya mendorong ke samping. Kecepatan perahu ke arah seberang tidak berubah.
meleset: Waktunya tetap. Lintasannya memang lebih panjang, tetapi perahunya juga bergerak lebih cepat. Buktikan di bawah.
:::

## Simulasi | Jadi juru mudi

:::alat perahu Sungai selebar 100 m
Atur haluannya, lalu seberangkan. Jejak percobaanmu tetap terlihat.
misi: waktu | Dengan haluan tegak lurus, bandingkan waktunya di dua arus yang berbeda
misi: tepat | Tiba tepat di dermaga seberang walaupun ada arus
misi: kalah | Buat arus lebih cepat daripada perahumu. Coba dua haluan, bisakah tiba tepat di dermaga?
:::

## Konsep dan contoh | Jumlahkan sebagai vektor

Kecepatan perahu terhadap tepi sungai adalah jumlah vektor kecepatan perahu dan arusnya.

:::svg gambar/segitiga-sungai.svg
Panah ungu menunjukkan arah gerak perahu yang sebenarnya.
:::

:::rumus Haluan tegak lurus
$$t = \frac{L}{v_p}$$
$$s = v_a t$$
- $L$: lebar sungai (m), $s$: jarak hanyutnya (m)
- $v_p$ dan $v_a$: kelajuan perahu dan arus (m/s)
:::

:::rumus Tiba tepat di seberang
$$v = \sqrt{v_p^2 - v_a^2}$$
$$t = \frac{L}{v}$$
- $v$: kelajuan resultan, tegak lurus arus (m/s)
:::

Cara kedua hanya mungkin kalau $v_p$ lebih besar daripada $v_a$.

:::bertahap
### Haluan tegak lurus
Sungai selebar 96 m. Perahu melaju 2,4 m/s dan arusnya 0,7 m/s. Di mana perahu itu tiba?
1. Waktunya $\frac{96}{2,4} = 40$ s.
2. Selama itu perahu hanyut $0,7 \times 40 = 28$ m ke hilir.
3. Kelajuannya terhadap tepi sungai $\sqrt{2,4^2 + 0,7^2} = 2,5$ m/s.
### Tepat di seberang
Sungai lain lebarnya 60 m. Perahu melaju 1,3 m/s dan arusnya 0,5 m/s. Haluannya dimiringkan ke hulu supaya tiba tepat di seberang.
1. Kelajuan resultannya $\sqrt{1,3^2 - 0,5^2} =$ [[1,2]] m/s.
2. Waktunya $60 : 1,2 =$ [[50]] s.
### Hujan di mata pelari
Hujan jatuh tegak 6 m/s. Seorang pelari melaju 4,5 m/s. Berapa kelajuan hujan menurut pelari itu?
jawab: 7,5
satuan: m/s
keliru: 10,5 | Arahnya tegak lurus, jadi pakai Pythagoras, bukan dijumlahkan.
keliru: 1,5 | Arahnya tegak lurus, jadi pakai Pythagoras, bukan dikurangkan.
bahas: Menurut pelari, hujan juga mendatanginya 4,5 m/s dari depan. Jadi kelajuannya $\sqrt{6^2 + 4,5^2} = 7,5$ m/s.
:::

:::svg gambar/hujan.svg
latar: gambar/hujan.webp
Hujannya sama. Bagi yang berlari, hujan datang miring dari depan.
:::

## Di dunia nyata | Melawan arus dan angin

:::nyata
### Pesawat mendarat menyamping
ikon: kompas
Saat angin bertiup dari samping, pilot mengarahkan hidung pesawat [agak ke arah datangnya angin](https://en.wikipedia.org/wiki/Crosswind_landing). Pesawatnya tampak miring, tetapi lintasannya lurus ke landasan.
### Payung dimiringkan ke depan
ikon: tetes
Berjalan cepat di bawah hujan dengan payung tegak membuat kakimu basah. Menurutmu hujan datang miring dari depan, jadi miringkan payungnya ke depan.
:::

## Cek | Uji pemahamanmu

:::cek
Perahu menyeberang dengan haluan tegak lurus arus. Kalau kelajuan arusnya menjadi dua kali, yang terjadi adalah …

- [ ] waktu menyeberang dan jarak hanyutnya tetap
- [ ] waktu menyeberangnya dua kali, jarak hanyutnya tetap
- [x] waktu menyeberangnya tetap, jarak hanyutnya dua kali
- [ ] waktu menyeberang dan jarak hanyutnya dua kali

Petunjuk: Kecepatan mana yang membawa perahu ke seberang?
Pembahasan: Ke arah seberang kecepatannya hanya kecepatan perahu, jadi waktunya tetap. Dalam waktu yang sama, arus yang dua kali lebih cepat membuat perahu hanyut dua kali lebih jauh.
:::

:::cek
Perahu yang kelajuannya 3,4 m/s harus tiba tepat di seberang sungai selebar 90 m. Arusnya 1,6 m/s. Waktu menyeberangnya …

- [x] 30 s
- [ ] 26,5 s
- [ ] 18 s
- [ ] 50 s

Petunjuk: Haluannya miring, jadi kecepatan perahu menjadi sisi miring segitiganya.
Pembahasan: Kelajuan resultannya $\sqrt{3,4^2 - 1,6^2} = 3$ m/s, jadi waktunya $\frac{90}{3} = 30$ s.
:::

:::cek
Arus sungai 2,5 m/s dan perahu hanya bisa melaju 2 m/s. Pernyataan yang benar adalah …

- [ ] Perahu tidak bisa sampai ke seberang sama sekali
- [ ] Perahu bisa tiba tepat di seberang kalau haluannya cukup miring
- [ ] Perahu tiba tepat di seberang kalau haluannya tegak lurus
- [x] Perahu bisa sampai ke seberang, tetapi pasti di sebelah hilir

Petunjuk: Coba gambarkan segitiga kecepatannya.
Pembahasan: Komponen ke arah hulu paling besar 2 m/s, kurang dari arusnya. Perahu tetap maju ke seberang, tetapi selalu hanyut ke hilir.
:::
