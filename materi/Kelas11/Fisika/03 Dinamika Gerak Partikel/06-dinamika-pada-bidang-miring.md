---
judul: Bidang Miring
soal: 9 | 9 | 15
ringkas: Di jalan yang menanjak, sebagian berat benda menarik ke bawah sepanjang jalan.
pola: sains
sampul: gambar/lajur-penyelamat.webp
skrip: newton
---

## Masalah | Lajur untuk truk yang remnya blong

![Truk bermuatan drum masuk ke lajur menanjak yang berisi kerikil tebal di tepi jalan tol](gambar/lajur-penyelamat.webp)

Di turunan panjang Tol Cipularang ada [lajur penyelamat](https://kumparan.com/kumparanoto/sudah-tahu-fungsi-lajur-penyelamat-di-ruas-tol-cipularang-1uIKlOJkmLS): jalan menanjak yang berisi kerikil dan pasir.

:::tanya
Kenapa truk yang remnya blong bisa berhenti di sana tanpa direm?
:::

## Tebak dulu | Kotak ringan, kotak berat

:::tebak ringan-berat
Kotak 2 kg dan kotak 8 kg dari bahan yang sama ditaruh di papan. Papannya dimiringkan pelan-pelan. Yang meluncur lebih dulu …
- kotak 2 kg
- kotak 8 kg
- * keduanya bersamaan
terbukti: Tarikan turun dan gesekannya sama-sama naik empat kali lipat, jadi massanya tercoret.
meleset: Bersamaan. Untuk kotak 8 kg, tarikan turun dan gesekannya sama-sama empat kali lebih besar.
:::

## Simulasi | Miringkan papannya

:::alat papan Kotak di papan
$\mu_s$ dan $\mu_k$ kayu 0,5 dan 0,3; karet 0,8 dan 0,6; es 0,1 dan 0,05. Ambil $g = 10$ m/s².
misi: batas | Cari sudut terbesar saat kotak 2 kg masih diam di kayu
misi: massa | Ganti dengan kotak 8 kg, lalu cari sudut batasnya lagi
misi: licin | Buat percepatannya lebih dari 6 m/s²
:::

## Konsep dan contoh | Berat dipecah dua

:::svg gambar/bidang-miring.svg
latar: gambar/bidang-miring.webp
Bagian $w \sin\theta$ menarik kotak turun. Bagian $w \cos\theta$ menekan papan, jadi gaya normalnya lebih kecil daripada berat.
:::

:::rumus Gaya di bidang miring
$$N = mg\cos\theta$$

$$\Sigma F = mg\sin\theta - f$$

$\theta$ sudut kemiringan, $f$ gaya gesek (N). Rumus kedua untuk benda yang meluncur turun.
:::

Tepat sebelum meluncur, $mg\sin\theta = \mu_s\, mg\cos\theta$. Massanya tercoret, dan tersisa $\mu_s = \tan\theta$.

:::bertahap
### Papan yang licin
Kotak 6 kg dilepas di papan licin dengan kemiringan $30^\circ$. Berapa percepatannya?
1. Tarikan turunnya $60 \times \sin 30^\circ = 30$ N.
2. Tidak ada gesekan, jadi $a = 30 \div 6 = 5$ m/s².
### Papan yang kasar
Kotak 5 kg meluncur di papan $53^\circ$ dengan $\mu_k = 0{,}5$. Pakai $\sin 53^\circ \approx 0{,}8$ dan $\cos 53^\circ \approx 0{,}6$.
1. Tarikan turunnya $50 \times 0{,}8 =$ [[40]] N.
2. Gaya normalnya $50 \times 0{,}6 =$ [[30]] N.
3. Gesekannya $0{,}5 \times 30 =$ [[15]] N.
4. Resultannya $40 - 15 = 25$ N.
5. $a = 25 \div 5 =$ [[5]] m/s².
### Motor naik ke bak pikap
Motor 150 kg didorong naik dengan kecepatan tetap di papan yang miring $37^\circ$. Gesekannya diabaikan. Berapa gaya dorong sejajar papan? Pakai $\sin 37^\circ \approx 0{,}6$.
jawab: 900
satuan: N
keliru: 1500 | Itu seluruh beratnya, seperti mengangkat motor tegak lurus ke atas.
keliru: 1200 | Itu $w\cos 37^\circ$, bagian yang menekan papan.
bahas: Kecepatannya tetap, jadi dorongannya sama dengan tarikan turunnya: $1.500 \times 0{,}6 = 900$ N.
:::

## Di dunia nyata | Membuat tanjakan lebih ringan

:::nyata
### Lajur penyelamat
ikon: lintasan
Tanjakannya menarik truk ke belakang, dan kerikilnya memberi hambatan yang besar. Keduanya mengurangi kecepatan truk.
### Jalan gunung
ikon: percabangan
Jalannya dibuat berkelok supaya kemiringannya kecil. Lebih jauh, tetapi mesin tidak perlu menarik terlalu kuat.
### Jalur kursi roda
ikon: segitiga-siku
Makin landai jalurnya, makin kecil gaya untuk mendorong kursi roda naik.
:::

## Cek | Uji pemahamanmu

:::cek
Karung 20 kg didorong naik papan $37^\circ$ dengan kecepatan tetap. Gesekannya 40 N. Dengan $\sin 37^\circ \approx 0{,}6$, gaya dorongnya …

- [ ] 80 N
- [ ] 120 N
- [x] 160 N
- [ ] 200 N

Petunjuk: Benda bergerak naik, jadi gesekannya mengarah ke mana?
Pembahasan: Tarikan turunnya $200 \times 0{,}6 = 120$ N, dan gesekannya juga mengarah turun. Jadi dorongannya $120 + 40 = 160$ N.
:::

:::cek
Papan dimiringkan pelan-pelan. Sepatu mulai meluncur tepat pada kemiringan $45^\circ$. Koefisien gesek statisnya …

- [x] 1
- [ ] 0,5
- [ ] 45
- [ ] tidak bisa dihitung tanpa massanya

Petunjuk: Pakai $\mu_s = \tan\theta$.
Pembahasan: $\tan 45^\circ = 1$, jadi $\mu_s = 1$. Massanya tidak diperlukan.
:::

:::cek
Papan yang tadinya mendatar dimiringkan makin tegak. Gaya normal pada kotak di atasnya …

- [ ] makin besar
- [x] makin kecil
- [ ] tetap sebesar berat kotak
- [ ] berubah menjadi gaya gesek

Petunjuk: Bagaimana nilai $\cos\theta$ saat sudutnya membesar?
Pembahasan: $N = mg\cos\theta$, dan $\cos\theta$ mengecil dari 1 menuju 0 saat papan makin tegak.
:::
