---
judul: Gaya Angkat Sayap
soal: 19, 20 | 6, 20 | 15
ringkas: Udara di atas sayap lebih cepat, jadi tekanannya lebih kecil. Selisih tekanan itulah yang mengangkat pesawat.
pola: sains
sampul: gambar/perintis.webp
skrip: dinamis
---

## Masalah | Tujuh ton yang terbang

![Pesawat kecil bermesin dua lepas landas dari landasan tanah di lembah pegunungan, dua anak melambai dari tepinya](gambar/perintis.webp)

Pesawat N219 buatan Indonesia bisa terbang dengan massa sampai 7.030 kg. [Sumber: Wikipedia](https://en.wikipedia.org/wiki/N-219)

:::tanya
Udara begitu ringan. Bagaimana ia bisa mengangkat benda tujuh ton?
:::

## Tebak dulu | Dua gumpal asap

:::tebak asap-sayap
Dua gumpal asap tiba di depan sayap bersamaan. Yang satu lewat atas, yang satu lewat bawah. Siapa yang lebih dulu sampai di belakang sayap?
- asap bawah
- keduanya bersamaan
- * asap atas
terbukti: Udara di atas sayap bergerak lebih cepat, jadi asapnya sampai lebih dulu.
meleset: Asap atas sampai lebih dulu, karena udara di atas sayap bergerak lebih cepat.
:::

## Simulasi | Mengangkat pesawat

:::alat sayap Penampang sayap
Lepaskan asapnya, lalu ubah sudut serang. Sudut serang adalah kemiringan sayap terhadap arah datangnya udara.
misi: asap | Lepaskan asap. Bagian mana yang sampai lebih dulu?
misi: angkat | Angkat pesawat ini pada laju 50 m/s
misi: nol | Cari sudut serang yang membuat gaya angkatnya nol
:::

## Konsep dan contoh | Dari laju menjadi gaya

:::svg gambar/sayap.svg
Bentuk aerofoil dan sudut serangnya membelokkan udara ke bawah dan mempercepat udara di atas sayap.
:::

:::rumus Gaya angkat
$$F = \frac{1}{2}\rho (v_a^2 - v_b^2) A$$

$v_a$ laju udara di atas sayap, $v_b$ di bawah sayap, $\rho$ massa jenis udara, dan $A$ luas sayap. Pesawat terangkat saat $F$ sama dengan atau lebih besar daripada beratnya.
:::

:::info Dari mana rumusnya?
Tebal sayap diabaikan, jadi ketinggiannya dianggap sama. Persamaan Bernoulli menjadi $p_b - p_a = \frac{1}{2}\rho (v_a^2 - v_b^2)$. Selisih tekanan ini bekerja pada seluruh luas sayap: $F = (p_b - p_a)A$.
:::

:::awas Bukan karena harus bertemu lagi
Ada penjelasan yang berkata udara di atas lebih cepat supaya bertemu lagi dengan udara di bawah pada saat yang sama. Itu keliru. Kamu sudah melihatnya di simulasi, dan percobaan di terowongan angin menunjukkan hal yang sama. [Sumber: NASA](https://www.nasa.gov/aeronautics/aeronautics-stem/bga/equal-transit-theory-interactive/)
:::

:::contoh Pesawat 1.500 kg
Sayap seluas 20 m² dilewati udara dengan laju 70 m/s di atas dan 60 m/s di bawah. Massa jenis udaranya 1,2 kg/m³. Apakah pesawatnya terangkat?

1. Selisih tekanannya $\frac{1}{2} \times 1,2 \times (70^2 - 60^2) = 780$ Pa.
2. Gaya angkatnya $780 \times 20 = 15600$ N.
3. Beratnya $1500 \times 10 = 15000$ N. Gaya angkatnya lebih besar 600 N.

Jawaban: ya, dengan resultan 600 N ke atas
:::

:::bertahap
### Mencari gaya angkat
Laju udara di atas sayap 85 m/s dan di bawahnya 75 m/s. Luas sayapnya 30 m², dan massa jenis udaranya 1 kg/m³.
1. $\frac{1}{2} \times 1 \times (7225 - 5625) = 800$ Pa.
2. $F = 800 \times 30 = 24000$ N.
### Sayap yang kecil
Laju di atas 45 m/s, di bawah 35 m/s, luasnya 10 m², dan massa jenis udaranya 1,2 kg/m³.
1. $\frac{1}{2} \times 1,2 \times (2025 - 1225) =$ [[480]] Pa
2. $F = 480 \times 10 =$ [[4800]] N
### Laju minimum untuk terbang
Pesawat 2.400 kg bersayap 20 m². Laju udara di bawah sayapnya 40 m/s, dan massa jenis udaranya 1,2 kg/m³. Berapa laju minimum udara di atas sayap supaya pesawat terangkat?
jawab: 60
satuan: m/s
keliru: 51 | Selisih tekanannya masih dikali $\frac{1}{2}$. Kalikan dulu dengan 2.
keliru: 42,4 | Itu memakai massanya. Ubah dulu menjadi berat, yaitu 24.000 N.
keliru: 44,7 | Kuadrat laju di bawah sayap, 1.600, belum ditambahkan.
bahas: Selisih tekanan yang diperlukan $\frac{24000}{20} = 1200$ Pa. Jadi $v_a^2 = 40^2 + \frac{2 \times 1200}{1,2} = 3600$, dan $v_a = 60$ m/s.
:::

## Di dunia nyata | Sayap yang bekerja dan yang gagal

:::nyata
### Sayap terbalik di mobil balap
ikon: spidometer
Sayap mobil balap dipasang terbalik, jadi gayanya ke bawah. Ban lebih kuat menekan jalan, dan mobil tidak mudah tergelincir di tikungan.
### Saat sudutnya terlalu besar
ikon: awan-matahari
Kalau sudut serang terlalu besar, aliran udara terlepas dari permukaan atas sayap dan gaya angkatnya tiba-tiba turun. Pilot menyebutnya *stall*.
:::

:::info Catatan buku
Angka di soal nomor 2 halaman 114 tidak wajar: gaya angkatnya lebih dari 16&nbsp;kali berat pesawat. Cara menghitungnya tetap bisa kamu latih.
:::

## Cek | Uji pemahamanmu

:::cek
Laju udara di atas dan di bawah sayap sama-sama menjadi dua kali semula. Gaya angkatnya menjadi …

- [ ] dua kali semula
- [x] empat kali semula
- [ ] delapan kali semula
- [ ] tetap

Petunjuk: Kedua laju itu dikuadratkan.
Pembahasan: $(2v_a)^2 - (2v_b)^2 = 4(v_a^2 - v_b^2)$, jadi gayanya empat kali semula.
:::

:::cek
Sayap mobil balap dipasang terbalik supaya gayanya ke bawah. Di mana udara bergerak lebih cepat?

- [x] di bawah sayap
- [ ] di atas sayap
- [ ] sama cepat di kedua sisi
- [ ] hanya di ujung sayap

Petunjuk: Gaya mengarah ke sisi yang tekanannya lebih kecil.
Pembahasan: Gaya ke bawah berarti tekanan di bawah sayap lebih kecil. Di sanalah udaranya lebih cepat.
:::

:::cek
Pesawat yang sama terbang lagi dengan muatan lebih berat. Sudut serangnya tidak diubah. Supaya terangkat, pesawat itu perlu …

- [ ] udara yang lebih renggang
- [ ] laju yang sama
- [ ] laju yang lebih kecil
- [x] laju yang lebih besar

Petunjuk: Gaya angkat yang diperlukan bertambah atau berkurang?
Pembahasan: Beratnya bertambah, jadi gaya angkatnya harus lebih besar. Dengan sudut serang yang sama, itu butuh laju yang lebih besar.
:::
