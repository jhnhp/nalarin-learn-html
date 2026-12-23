---
mapel: Matematika
kelas: Kelas 8
bab: 2 Teorema Pythagoras
judul: Teorema Pythagoras
ringkas: Sebuah lemari pas di kamarmu, tetapi tidak bisa didirikan. Cari tahu sebabnya, temukan polanya, lalu buktikan sendiri dengan menggeser gambar.
pola: matematika
sampul: aset/gambar/lain-lemari.webp
menonjol: Teka-teki lemari yang tersangkut, bukti yang bisa digeser, lalu contoh bertahap dari melihat sampai mengerjakan sendiri.
skrip: pythagoras
---
## Teka-teki | Lemarinya lebih pendek dari kamarnya. Kenapa tersangkut?

![Lemari kayu dimiringkan di kamar dengan langit-langit rendah](aset/gambar/lain-lemari.webp "Ilustrasi. Lemari yang dirakit rebah harus diputar dulu sebelum berdiri.")

Lemari ini tingginya 2,4 m dan tebalnya 0,7 m. Langit-langit kamarnya 2,45 m, jadi masih ada sisa 5 cm. Lemari dirakit rebah di lantai, lalu ditegakkan. Coba dirikan.

:::alat lemari Dirikan lemarinya
Kamar dilihat dari samping. Lemarinya berputar pada sudut bawahnya.
:::

:::tanya
Tanpa mencoba-coba, setinggi apa langit-langit yang dibutuhkan supaya lemari itu bisa berdiri?
:::

## Cari polanya | Kapan dua persegi kecil sama luasnya dengan yang besar?

Setiap sisi segitiga di bawah ini punya persegi. Bandingkan jumlah luas dua persegi di sisi $a$ dan $b$ dengan luas persegi di sisi $c$.

:::alat persegi Tiga persegi, satu segitiga
Angka di dalam persegi adalah luasnya.
:::

Untuk sudut lancip, persegi $c$ terlalu kecil. Untuk sudut tumpul, terlalu besar. Pas hanya di **satu sudut: 90°**.

## Kenapa begitu | Geser, jangan dihitung

Beberapa contoh yang cocok belum membuktikan apa-apa. Mungkin saja contoh berikutnya gagal. Gambar ini berlaku untuk semua segitiga siku-siku sekaligus.

:::alat geser-segitiga Empat segitiga di kotak yang sama
Keempat segitiganya siku-siku dan sama persis, dengan sisi siku-siku a dan b serta sisi miring c.
:::

Kotak luarnya sama dan segitiganya sama, jadi ruang kosongnya juga sama luas. Sebelum digeser luasnya $c^2$, sesudahnya $a^2 + b^2$.

:::info Sudah dikenal jauh sebelum Pythagoras
Tablet tanah liat Plimpton 322 dari Babilonia, dibuat sekitar 1800 SM, memuat deretan bilangan yang cocok dengan pola ini. Umurnya lebih dari 1.000 tahun lebih tua daripada Pythagoras. Untuk apa tablet itu dibuat masih diperdebatkan. Sumber: [ISAW New York University](https://isaw.nyu.edu/exhibitions/before-pythagoras/items/plimpton-322/) dan [MacTutor](https://mathshistory.st-andrews.ac.uk/HistTopics/Babylonian_Pythagoras/).
:::

## Rumus dan syaratnya | Jawaban untuk lemari itu

:::rumus Teorema Pythagoras
$$a^2 + b^2 = c^2$$
- $a$, $b$: dua sisi yang mengapit sudut siku-siku
- $c$: sisi miring, yaitu sisi di depan sudut siku-siku
:::

Syaratnya satu: segitiganya **harus siku-siku**. Aturan ini juga berlaku terbalik. Kalau panjang ketiga sisinya memenuhi rumus itu, sudut di depan sisi terpanjang pasti 90°.

:::contoh Setinggi apa langit-langitnya?
Lemari setinggi 2,4 m dan setebal 0,7 m diputar dari rebah sampai tegak. Berapa titik tertinggi yang dilewatinya?
1. Jarak terjauh di sisi samping lemari adalah diagonalnya. Saat diagonal itu tegak lurus lantai, ujungnya berada di titik tertinggi.
2. Tinggi dan tebal lemari mengapit sudut siku-siku, jadi diagonalnya adalah sisi miring: $c^2 = 2,4^2 + 0,7^2 = 5,76 + 0,49 = 6,25$
3. Ambil akarnya: $c = \sqrt{6,25} = 2,5$
Jawaban: Langit-langitnya minimal 2,5 m. Kamar tadi hanya 2,45 m, kurang 5 cm. Itu sebabnya lemari tinggi sering harus dirakit sambil berdiri.
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Kawat penahan tiang
gambar: aset/gambar/mtk-tiang.svg
Sebuah tiang jemuran setinggi 2,4 m berdiri tegak. Kawat dipasang dari puncaknya ke patok yang berjarak 1 m dari kaki tiang. Berapa panjang kawatnya?
1. Tiang tegak lurus dengan tanah, jadi sudut siku-sikunya di kaki tiang.
2. Kawat ada di depan sudut siku-siku, berarti kawat adalah sisi miring $c$.
3. $c^2 = 2,4^2 + 1^2 = 5,76 + 1 = 6,76$
4. $c = \sqrt{6,76} = 2,6$, jadi panjang kawatnya 2,6 m.
### Papan bongkar muat
gambar: aset/gambar/mtk-papan.svg
Papan sepanjang 3,7 m dipasang miring dari tanah ke bak truk. Jarak mendatarnya 3,5 m. Setinggi apa bak truk itu dari tanah?
1. Kali ini yang diketahui sisi miringnya. Tinggi bak adalah salah satu sisi siku-siku, jadi kuadratnya **dikurangkan**.
2. Kuadrat panjang papan: $3,7^2 =$ [[13,69]]
3. Kuadrat jarak mendatar: $3,5^2 =$ [[12,25]]
4. Kuadrat tinggi bak, dari selisih keduanya: [[1,44]]
5. Akarkan. Tinggi baknya [[1,2]] m.
### Penyangga rak
gambar: aset/gambar/mtk-rak.svg
Batang penyangga menghubungkan titik 28 cm di papan rak dengan titik 21 cm di dinding. Dinding dan papan rak saling tegak lurus. Berapa panjang batang itu?
jawab: 35
satuan: cm
keliru: 49 | Kamu menjumlahkan panjang sisinya. Yang dijumlahkan adalah **kuadratnya**.
keliru: 1225 | Itu baru $c^2$. Ambil akarnya.
keliru: 18,52 | Kamu mengurangkan. Batang ini di depan sudut siku-siku, jadi ia sisi miring.
bahas: $c = \sqrt{28^2 + 21^2} = \sqrt{784 + 441} = \sqrt{1.225} = 35$ cm.
:::

## Jebakan umum | Tiga kesalahan yang paling sering

:::jebakan
### Akar tidak bisa dibagi ke tiap suku
salah: $\sqrt{a^2 + b^2} = a + b$
benar: $\sqrt{a^2 + b^2}$ dihitung setelah dijumlahkan
Kalau $a + b$ benar, berjalan memotong lapangan sama jauhnya dengan berjalan lewat pinggir. Padahal memotong selalu lebih dekat.
### Sisi miring bukan selalu yang dicari
salah: Selalu menjumlahkan dua angka di soal
benar: Cari dulu sudut siku-sikunya, sisi di depannya adalah $c$
Kalau $c$ sudah diketahui, sisi lainnya didapat dengan mengurangkan: $a^2 = c^2 - b^2$.
### Tidak semua segitiga boleh
salah: Memakai rumus ini karena bentuknya segitiga
benar: Pastikan ada sudut 90°
Kamu sudah melihatnya di alat tiga persegi. Digeser ke 85° saja, kedua luasnya tidak lagi sama.
:::

## Cek | Uji pemahamanmu

:::cek
Persegi di dua sisi siku-siku sebuah segitiga luasnya 20 cm² dan 29 cm². Berapa panjang sisi miringnya?
- [x] 7 cm
- [ ] 24,5 cm
- [ ] 49 cm
- [ ] Harus tahu panjang kedua sisinya dulu
Petunjuk: Apa hubungan luas ketiga persegi pada segitiga siku-siku?
Pembahasan: Luas persegi di sisi miring $20 + 29 = 49$ cm², jadi sisinya $\sqrt{49} = 7$ cm.
:::

:::cek
Tukang menandai titik 60 cm di satu dinding dan 80 cm di dinding lain, keduanya diukur dari pojok ruangan. Jarak kedua tanda itu 98 cm. Bagaimana sudut pojoknya?
- [ ] Tepat 90°
- [x] Sedikit kurang dari 90°
- [ ] Sedikit lebih dari 90°
- [ ] Tidak bisa diketahui tanpa busur
Petunjuk: Hitung dulu jarak yang seharusnya kalau pojoknya tepat siku-siku.
Pembahasan: Kalau siku-siku, jaraknya $\sqrt{60^2 + 80^2} = 100$ cm. Jarak aslinya lebih pendek, jadi kedua dinding sedikit merapat dan sudutnya lancip.
:::

:::cek
Sebuah segitiga siku-siku punya sisi 9, 40, dan 41. Sudut siku-sikunya ada di antara sisi yang mana?
- [x] 9 dan 40
- [ ] 9 dan 41
- [ ] 40 dan 41
- [ ] Bisa di mana saja
Petunjuk: Sisi miring adalah sisi terpanjang.
Pembahasan: $9^2 + 40^2 = 81 + 1.600 = 1.681 = 41^2$. Sisi 41 adalah sisi miring, dan sudut siku-siku selalu diapit dua sisi lainnya.
:::
