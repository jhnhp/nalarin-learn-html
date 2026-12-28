---
judul: Identitas Trigonometri
soal: 13
ringkas: Sinus dan kosinus saling mengatur. Kalau yang satu naik, yang lain turun, dan jumlah kuadratnya selalu 1.
pola: matematika
sampul: gambar/pythagoras.webp
skrip: trigonometri
---

## Teka-teki | Manik dari dua kotak kecil

![Segitiga siku-siku dengan kotak persegi berisi manik-manik di ketiga sisinya](gambar/pythagoras.webp)

Setiap sisi segitiga ini punya kotak persegi berisi manik.

:::tebak manik
Kalau isi kedua kotak kecil dipindahkan ke kotak besar yang kosong, maniknya …
- kurang
- * tepat memenuhi
- bersisa
terbukti: $36 + 64 = 100$ manik. Itulah teorema Pythagoras.
meleset: Tepat memenuhi: $36 + 64 = 100$ manik. Itulah teorema Pythagoras.
:::

## Cari polanya | Bagaimana kalau sisi miringnya 1?

:::alat identitas Dua bagian dari satu batang
Bagian jingga adalah $\sin^2\theta$, dan bagian hijau $\cos^2\theta$.
misi: seperempat | Buat $\sin^2\theta$ tepat 0,25
misi: sembilan | Buat $\sin^2\theta$ lebih dari 0,9
:::

Batasnya bergeser, tetapi panjang seluruh batangnya tetap 1.

## Kenapa begitu | Bagi dengan kuadrat sisi miring

$$\text{depan}^2 + \text{samping}^2 = \text{miring}^2$$

Bagi semua suku dengan $\text{miring}^2$. Suku pertama menjadi kuadrat sinus, suku kedua menjadi kuadrat kosinus, dan ruas kanannya 1.

## Rumus dan syaratnya | Berlaku untuk semua sudut

:::rumus Dua identitas dasar
$$\sin^2\theta + \cos^2\theta = 1$$
$$\tan\theta = \frac{\sin\theta}{\cos\theta}, \quad \cos\theta \neq 0$$
:::

**Identitas** adalah persamaan yang benar untuk semua nilai $\theta$ yang diizinkan. Tulisan $\sin^2\theta$ berarti $(\sin\theta)^2$: hitung sinusnya dulu, lalu kuadratkan.

Dari identitas pertama didapat dua bentuk lain yang sering dipakai:

$$\sin^2\theta = 1 - \cos^2\theta$$
$$\cos^2\theta = 1 - \sin^2\theta$$

## Contoh bertahap | Mencari dan menyederhanakan

:::bertahap
### Dari sinus ke kosinus
Sudut $\theta$ lancip dan $\sin\theta = 0,6$. Tentukan $\cos\theta$.
1. $\cos^2\theta = 1 - 0,6^2 = 0,64$
2. Karena $\theta$ lancip, kosinusnya positif: $\cos\theta = 0,8$.
### Di kuadran II
Sudut $\theta$ di kuadran II dan $\sin\theta = \frac{12}{13}$. Tentukan $\cos\theta$.
1. $\cos^2\theta = 1 - \frac{144}{169} =$ [[25/169]]
2. Di kuadran II kosinus bertanda [[negatif|minus]].
3. $\cos\theta =$ [[-5/13]]
### Menyederhanakan
Berapa nilai $5\sin^2 20^\circ + 5\cos^2 20^\circ$?
jawab: 5
keliru: 1 | Keluarkan faktor 5 dulu. Yang bernilai 1 adalah isi kurungnya.
keliru: 10 | Jumlah $\sin^2 20^\circ + \cos^2 20^\circ$ adalah 1, bukan 2.
bahas: $5(\sin^2 20^\circ + \cos^2 20^\circ) = 5 \times 1 = 5$. Sudutnya tidak perlu dihitung.
:::

## Jebakan umum | Kuadratnya jangan hilang

:::jebakan
### Tanpa kuadrat
salah: $\sin\theta + \cos\theta = 1$
benar: $\sin^2\theta + \cos^2\theta = 1$
Coba 45°: $\frac12\sqrt2 + \frac12\sqrt2 = \sqrt2$, bukan 1.
### Sudut yang dikuadratkan
salah: $\sin^2 30^\circ = \sin 900^\circ$
benar: $\sin^2 30^\circ = \left(\frac12\right)^2 = \frac14$
### Sudutnya berbeda
salah: $\sin^2 20^\circ + \cos^2 50^\circ = 1$
benar: Identitasnya hanya berlaku kalau kedua sudutnya sama
:::

## Cek | Uji pemahamanmu

:::cek
Bentuk $(1 - \cos\theta)(1 + \cos\theta)$ sama dengan …

- [ ] $\cos^2\theta$
- [x] $\sin^2\theta$
- [ ] 1
- [ ] $1 - \sin^2\theta$

Petunjuk: Kalikan dulu. Suku tengahnya saling menghapus.
Pembahasan: Hasilnya $1 - \cos^2\theta$, dan itu sama dengan $\sin^2\theta$.
:::

:::cek
Sudut $\theta$ lancip dan $\cos\theta = \frac{9}{41}$. Nilai $\sin\theta$ adalah …

- [x] $\frac{40}{41}$
- [ ] $\frac{32}{41}$
- [ ] $\frac{9}{40}$
- [ ] $\frac{41}{40}$

Petunjuk: $\sin^2\theta = 1 - \frac{81}{1681}$.
Pembahasan: $\sin^2\theta = \frac{1600}{1681}$, jadi $\sin\theta = \frac{40}{41}$. Pecahan $\frac{32}{41}$ berasal dari $1 - \frac{9}{41}$, tanpa kuadrat.
:::

:::cek
Kalau $\sin\theta = 3\cos\theta$, nilai $\tan\theta$ adalah …

- [ ] $\frac13$
- [ ] 1
- [x] 3
- [ ] $\sqrt3$

Petunjuk: Bagi kedua ruas dengan $\cos\theta$.
Pembahasan: $\frac{\sin\theta}{\cos\theta} = 3$, dan ruas kirinya adalah tangen.
:::
