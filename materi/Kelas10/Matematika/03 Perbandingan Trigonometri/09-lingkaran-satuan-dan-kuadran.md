---
judul: Lingkaran Satuan
ringkas: Di kincir ria, sudutnya boleh lebih dari 90°. Sinus menjadi ketinggian kabin, dan kosinus letak mendatarnya.
pola: matematika
sampul: gambar/kincir.webp
skrip: trigonometri
lama: sudut-berelasi-antar-kuadran
---

## Teka-teki | Kabin yang sama tinggi

![Kincir ria dengan dua belas kabin berwarna di taman hiburan](gambar/kincir.webp)

Segitiga siku-siku hanya punya sudut sampai 90°. Kincir ini berputar sampai 360°, dan ketinggian kabinnya naik turun.

:::tebak setinggi
Dalam satu putaran, berapa kali sebuah kabin berada di ketinggian yang sama, selain di titik tertinggi dan terendah?
- Sekali
- * Dua kali
- Empat kali
terbukti: Sekali saat naik, sekali saat turun.
meleset: Dua kali, yaitu sekali saat naik dan sekali saat turun.
:::

## Cari polanya | Putar kincirnya

Jari-jari kincir ini 1 satuan, dan pusatnya di titik asal. Ketinggian diukur dari pusatnya.

:::alat kincir Kincir berjari-jari 1
Kabin jingga mulai dari sebelah kanan, lalu naik.
misi: puncak | Bawa kabin ke titik tertinggi
misi: kembar | Berhenti di dua sudut yang sinusnya 0,5
misi: negatif | Cari tempat yang sinus dan kosinusnya negatif
:::

## Kenapa begitu | Sisi miringnya 1

Garis dari pusat ke kabin panjangnya 1. Di kuadran I, garis itu sisi miring segitiga, jadi sinusnya $\frac{y}{1} = y$ dan kosinusnya $\frac{x}{1} = x$. Di kuadran lain artinya dibuat sama: baca saja koordinatnya, termasuk tandanya.

## Rumus dan syaratnya | Baca koordinatnya

:::definisi Sinus dan kosinus untuk semua sudut
Titik di lingkaran satuan yang diputar sejauh $\theta$ dari sumbu $x$ positif, berlawanan arah jarum jam, adalah $(\cos\theta, \sin\theta)$.
$$\tan\theta = \frac{\sin\theta}{\cos\theta}, \quad \cos\theta \neq 0$$
:::

:::svg gambar/kuadran.svg
Yang bernilai positif di setiap kuadran. Tiga titik lain adalah cerminan titik di kuadran I.
:::

Sudut di kuadran lain bisa dikembalikan ke sudut lancip $a$:

| Sudutnya | sin | cos | tan |
|---|:--:|:--:|:--:|
| $180^\circ - a$ | $\sin a$ | $-\cos a$ | $-\tan a$ |
| $180^\circ + a$ | $-\sin a$ | $-\cos a$ | $\tan a$ |
| $360^\circ - a$ atau $-a$ | $-\sin a$ | $\cos a$ | $-\tan a$ |

Sudut negatif berarti berputar searah jarum jam.

## Contoh bertahap | Kuadran, sudut lancip, tanda

:::bertahap
### Kuadran II
Tentukan $\cos 120^\circ$.
1. 120° ada di kuadran II, dan di sana kosinus negatif.
2. $120^\circ = 180^\circ - 60^\circ$, jadi sudut lancipnya 60°.
3. $\cos 120^\circ = -\cos 60^\circ = -\frac12$
### Kuadran III
Tentukan $\sin 210^\circ$.
1. 210° ada di kuadran [[III|3|tiga]].
2. $210^\circ = 180^\circ +$ [[30]]°.
3. Tanda sinusnya [[negatif|minus]], jadi $\sin 210^\circ = -\frac12$.
### Kuadran IV
Berapa nilai $\tan 315^\circ$?
jawab: -1
keliru: 1 | Di kuadran IV, sinus negatif dan kosinus positif. Apa tanda hasil baginya?
keliru: 0 | Sudut lancipnya $360^\circ - 315^\circ = 45^\circ$.
bahas: $315^\circ = 360^\circ - 45^\circ$, jadi $\tan 315^\circ = -\tan 45^\circ = -1$.
:::

## Jebakan umum | Tandanya tertinggal

:::jebakan
### Lupa memeriksa kuadran
salah: $\cos 150^\circ = \frac12\sqrt3$
benar: $\cos 150^\circ = -\frac12\sqrt3$
### Sudut lancip diukur ke sumbu y
salah: 120° lewat 30° dari sumbu $y$, jadi $\cos 120^\circ = -\cos 30^\circ$
benar: $120^\circ = 180^\circ - 60^\circ$, jadi $\cos 120^\circ = -\cos 60^\circ$
Kalau diukur dari sumbu $y$, sinus dan kosinusnya bertukar. Lebih aman selalu mengukur ke sumbu $x$.
:::

## Cek | Uji pemahamanmu

:::cek
Nilai $\sin 135^\circ$ adalah …

- [ ] $-\frac12\sqrt2$
- [ ] $\frac12$
- [ ] $-1$
- [x] $\frac12\sqrt2$

Petunjuk: Di kuadran II kabinnya masih di atas pusat.
Pembahasan: $135^\circ = 180^\circ - 45^\circ$, dan sinus di kuadran II positif. Jadi nilainya sama dengan $\sin 45^\circ$.
:::

:::cek
Sudut $\theta$ dengan $\sin\theta$ negatif dan $\cos\theta$ positif berada di kuadran …

- [ ] I
- [ ] II
- [ ] III
- [x] IV

Petunjuk: Di sebelah kanan pusat, tetapi di bawah.
Pembahasan: Kosinus positif berarti di kanan, sinus negatif berarti di bawah. Itu kuadran IV.
:::

:::cek
Nilai $\cos(-60^\circ)$ adalah …

- [ ] $-\frac12$
- [ ] $-\frac12\sqrt3$
- [x] $\frac12$
- [ ] $\frac12\sqrt3$

Petunjuk: Putar 60° searah jarum jam. Letak mendatarnya di kanan atau di kiri?
Pembahasan: Titiknya di kuadran IV, jadi kosinusnya positif dan sama dengan $\cos 60^\circ$.
:::
