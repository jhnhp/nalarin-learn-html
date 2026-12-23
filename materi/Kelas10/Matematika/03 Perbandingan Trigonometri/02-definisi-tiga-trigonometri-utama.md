---
judul: Sinus, Kosinus, dan Tangen
soal: 1, 4, 12
ringkas: Ukuran segitiganya boleh berubah. Selama sudutnya sama, hasil bagi sisi-sisinya tidak ikut berubah.
pola: matematika
sampul: gambar/tiga-tiang.webp
skrip: trigonometri
---

## Teka-teki | Tiga tiang, tiga bayangan

![Tiga tiang dengan tinggi berbeda di lapangan. Bayangannya jatuh ke arah yang sama dengan panjang berbeda](gambar/tiga-tiang.webp)

Ketiga tiang ini difoto pada saat yang sama. Tinggi tiang dan panjang bayangannya berbeda-beda.

:::tebak bayangan
Apa yang tetap sama di ketiganya?
- Selisih tinggi tiang dan panjang bayangannya
- * Hasil bagi tinggi tiang dan panjang bayangannya
- Tidak ada yang sama
terbukti: Sinar Mataharinya sejajar, jadi segitiganya sebangun.
meleset: Yang sama hasil baginya. Sinar Mataharinya sejajar, jadi ketiga segitiganya sebangun.
:::

## Cari polanya | Ganti pohonnya, lalu ganti sudutnya

:::alat bayangan Pohon dan bayangannya
Perhatikan kotak terakhir saat kamu mengganti pohon.
misi: tiga | Coba ketiga pohon tanpa mengubah sudutnya
misi: satu | Buat bayangan sepanjang pohonnya
:::

Hasil baginya berubah hanya saat sudutnya berubah. Perbandingan tinggi dan bayangan itu disebut **tangen** sudutnya.

## Kenapa begitu | Segitiganya sebangun

Dua segitiga siku-siku yang satu sudut lancipnya sama pasti sebangun. Kalau satu sisi menjadi dua kali, sisi lain juga dua kali, jadi hasil baginya tetap. Ini berlaku untuk pasangan sisi mana pun.

:::alat segitiga Tiga hasil bagi
Ubah ukurannya dulu, baru sudutnya.
misi: tetap | Coba tiga ukuran dengan sudut yang sama
misi: setengah | Cari sudut dengan sinus tepat 0,5
misi: kembar | Cari sudut dengan sinus dan kosinus yang sama
:::

## Rumus dan syaratnya | Tiga perbandingan

:::rumus Untuk sudut lancip θ di segitiga siku-siku
$$\sin\theta = \frac{\text{depan}}{\text{miring}}$$
$$\cos\theta = \frac{\text{samping}}{\text{miring}}$$
$$\tan\theta = \frac{\text{depan}}{\text{samping}}$$
:::

Nilainya tidak bersatuan karena panjang dibagi panjang. Sinus dan kosinus sudut lancip selalu kurang dari 1, sebab sisi miring paling panjang.

:::sejarah Kata sinus lahir dari salah baca
Matematikawan India menyebut sinus *jya*. Penulis Arab meniru bunyinya menjadi *jiba*, kata yang tidak punya arti. Belakangan tulisannya menjadi *jaib*, yang berarti lipatan. Penerjemah Eropa lalu memakai kata Latin untuk lipatan: *sinus*. Sumber: [MacTutor, Universitas St Andrews](https://mathshistory.st-andrews.ac.uk/HistTopics/Trigonometric_functions/).
:::

## Contoh bertahap | Dari sisi, atau dari satu nilai

Kalau baru dua sisi yang diketahui, cari sisi ketiga dengan Pythagoras.

:::bertahap
### Tiga sisi diketahui
Segitiga $PQR$ siku-siku di $Q$, $PQ = 15$, $QR = 8$, dan $PR = 17$. Tentukan sinus, kosinus, dan tangen sudut $P$.
1. Dari $P$: depannya $QR = 8$, sampingnya $PQ = 15$, miringnya $PR = 17$.
2. $\sin P = \frac{8}{17}$ dan $\cos P = \frac{15}{17}$
3. $\tan P = \frac{8}{15}$
### Hanya satu nilai diketahui
Sudut $\theta$ lancip dan $\cos\theta = \frac{7}{25}$. Tentukan $\sin\theta$ dan $\tan\theta$.
1. Gambar segitiga dengan sisi samping 7 dan sisi miring [[25]].
2. Sisi depannya $\sqrt{25^2 - 7^2} = \sqrt{576} =$ [[24]].
3. $\sin\theta =$ [[24/25|0,96]]
4. $\tan\theta =$ [[24/7]]
### Selisih dua nilai
Sudut $\theta$ lancip dan $\tan\theta = \frac{20}{21}$. Berapa $\cos\theta - \sin\theta$? Tulis sebagai pecahan.
jawab: 1/29
keliru: 1 | Itu $21 - 20$. Masing-masing sisi masih harus dibagi sisi miring.
keliru: 1/41 | Sisi miring dicari dengan Pythagoras, bukan dengan menjumlahkan.
bahas: Sisi miringnya $\sqrt{20^2 + 21^2} = 29$. Jadi $\frac{21}{29} - \frac{20}{29} = \frac{1}{29}$.
:::

## Jebakan umum | Pembagi yang tertukar

:::jebakan
### Sinus dibagi sisi samping
salah: $\sin P = \frac{8}{15}$
benar: $\sin P = \frac{8}{17}$
Sinus dan kosinus selalu dibagi sisi miring. Yang dibagi sisi samping hanya tangen.
### Menjumlahkan sisi
salah: Sisi 7 dan 25, jadi sisi ketiganya selisihnya
benar: Sisi ketiganya $\sqrt{25^2 - 7^2} = 24$
### Sinus dianggap perkalian
salah: $\sin 60^\circ = 2 \times \sin 30^\circ$
benar: $\sin 60^\circ \approx 0,866$, sedangkan $2 \times \sin 30^\circ = 1$
:::

## Cek | Uji pemahamanmu

:::cek
Segitiga siku-siku punya sisi 9 cm, 40 cm, dan 41 cm. Sudut $\alpha$ di seberang sisi 9 cm. Nilai $\cos\alpha$ adalah …

- [ ] $\frac{9}{41}$
- [ ] $\frac{9}{40}$
- [ ] $\frac{41}{40}$
- [x] $\frac{40}{41}$

Petunjuk: Sisi terpanjang adalah sisi miring. Mana yang menempel di $\alpha$?
Pembahasan: Sisi sampingnya 40 cm dan sisi miringnya 41 cm. Pecahan $\frac{9}{41}$ adalah sinusnya.
:::

:::cek
Sudut $\beta$ lancip dan $\sin\beta = \frac{8}{17}$. Nilai $\tan\beta$ adalah …

- [ ] $\frac{15}{17}$
- [x] $\frac{8}{15}$
- [ ] $\frac{15}{8}$
- [ ] $\frac{8}{9}$

Petunjuk: Cari sisi samping dengan Pythagoras.
Pembahasan: Sisi sampingnya $\sqrt{17^2 - 8^2} = 15$, jadi tangennya $\frac{8}{15}$. Pecahan $\frac{8}{9}$ berasal dari $17 - 8$, dan itu bukan cara mencari sisi.
:::

:::cek
Semua sisi sebuah segitiga siku-siku diperbesar tiga kali. Nilai sinus sudut lancipnya …

- [x] tetap
- [ ] menjadi tiga kali
- [ ] menjadi sepertiga
- [ ] menjadi sembilan kali

Petunjuk: Apa yang terjadi pada pembilang dan penyebutnya?
Pembahasan: Sisi depan dan sisi miring sama-sama menjadi tiga kali, jadi hasil baginya tidak berubah.
:::
