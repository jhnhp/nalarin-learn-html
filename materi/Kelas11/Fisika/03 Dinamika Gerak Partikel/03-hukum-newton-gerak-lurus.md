---
judul: Hukum II Newton
soal: 2, 7 | 7
ringkas: Gaya membuat benda dipercepat, dan massa mempersulitnya.
pola: sains
sampul: gambar/kapal.webp
skrip: newton
---

## Masalah | Kapal yang sulit direm

![Kapal peti kemas raksasa melaju di laut, jauh lebih besar daripada perahu nelayan di depannya](gambar/kapal.webp)

Kapal peti kemas sepanjang 350 m boleh membutuhkan [lebih dari 5 km](https://www.deutsche-flagge.de/en/yarn-q-a/how-long-does-it-take-for-a-large-ship-to-come-to-a-stop) untuk berhenti, padahal mesinnya sudah berputar mundur sekuat tenaga.

:::tanya
Mesin kapal itu luar biasa kuat. Kenapa berhentinya tetap lama?
:::

## Tebak dulu | Tali yang dimiringkan

:::tebak miring
Koper ditarik mendatar di lantai licin. Lalu talinya dimiringkan ke atas, dengan besar tarikan yang sama. Percepatannya …
- bertambah
- tetap
- * berkurang
terbukti: Hanya bagian tarikan yang mendatar yang mempercepat koper. Sisanya menarik ke atas.
meleset: Berkurang. Sebagian tarikannya sekarang mengarah ke atas, jadi yang menarik ke depan lebih kecil.
:::

## Simulasi | Tarik kopernya

:::alat koper Koper di bandara
Koper bermassa 12 kg dan lantainya licin. $g = 10$ m/s², $\sin 37^\circ \approx 0{,}6$, dan $\sin 53^\circ \approx 0{,}8$.
misi: tiga | Tarik mendatar sampai percepatannya 3 m/s²
misi: ringan | Buat gaya normalnya tinggal setengah beratnya
misi: berat | Buat gaya normalnya lebih besar daripada beratnya
:::

## Konsep dan contoh | Hukum II Newton

:::rumus Hukum II Newton
$$\Sigma F = ma$$

$$a = \frac{\Sigma F}{m}$$

$\Sigma F$ resultan gaya (N), $m$ massa (kg), dan $a$ percepatan (m/s²). Percepatan berbanding lurus dengan gaya, berbanding terbalik dengan massa, dan arahnya sama dengan resultan gaya.
:::

Gaya yang miring dipecah dulu menjadi dua bagian yang saling tegak lurus.

:::svg gambar/komponen.svg
latar: gambar/komponen.webp
Bagian mendatar (horizontal) mempercepat koper. Bagian tegak (vertikal) ikut mengangkatnya, jadi lantai menahan lebih sedikit.
:::

:::bertahap
### Gerobak pasar
Gerobak 25 kg didorong mendatar 80 N. Hambatannya 30 N. Berapa percepatannya?
1. Resultannya $\Sigma F = 80 - 30 = 50$ N.
2. $a = 50 \div 25 = 2$ m/s².
### Motor yang mulai melaju
Motor dan pengendaranya 180 kg. Dari diam, kecepatannya menjadi 15 m/s dalam 5 s. Berapa resultan gayanya?
1. Dari rumus GLBB, $a = 15 \div 5 =$ [[3]] m/s².
2. $\Sigma F = 180 \times 3 =$ [[540]] N.
### Peti yang ditarik miring
Peti 10 kg di lantai licin ditarik 60 N dengan tali yang miring $53^\circ$ ke atas. Berapa percepatannya? Pakai $\cos 53^\circ \approx 0{,}6$.
jawab: 3,6
satuan: m/s²
keliru: 6 | Itu kalau talinya mendatar. Ambil dulu bagian yang mendatar.
keliru: 4,8 | Itu memakai $\sin 53^\circ$, bagian yang menarik ke atas.
bahas: Bagian mendatarnya $60 \times 0{,}6 = 36$ N, jadi $a = 36 \div 10 = 3{,}6$ m/s².
:::

:::info Dua cara mengukur massa
Neraca membandingkan berat benda: itu **massa gravitasi**. Hukum II membagi gaya dengan percepatannya: itu **massa kelembaman**. Semua percobaan memberi angka yang sama, jadi keduanya cukup disebut massa.
:::

## Di dunia nyata | Gaya, massa, percepatan

:::nyata
### Kapal peti kemas
ikon: gelombang
Massanya luar biasa besar. Gaya mesin sekuat itu hanya memberinya perlambatan yang sangat kecil.
### Sepeda balap
ikon: putaran
Rangkanya dibuat seringan mungkin, supaya kayuhan yang sama memberi percepatan lebih besar.
### Troli belanja
ikon: keranjang
Troli penuh lebih berat didorong **dan** lebih sulit dihentikan.
:::

## Cek | Uji pemahamanmu

:::cek
Resultan gaya 24 N membuat sebuah balok dipercepat 3 m/s². Massa balok itu …

- [ ] 72 kg
- [ ] 21 kg
- [x] 8 kg
- [ ] 0,125 kg

Petunjuk: Susun ulang $\Sigma F = ma$ supaya $m$ sendirian.
Pembahasan: $m = 24 \div 3 = 8$ kg.
:::

:::cek
Benda 4 kg ditarik 15 N ke kanan dan 7 N ke kiri di lantai licin. Percepatannya …

- [ ] 5,5 m/s² ke kanan
- [x] 2 m/s² ke kanan
- [ ] 8 m/s² ke kanan
- [ ] 2 m/s² ke kiri

Petunjuk: Cari resultannya dulu, baru bagi dengan massa.
Pembahasan: $\Sigma F = 15 - 7 = 8$ N ke kanan, jadi $a = 8 \div 4 = 2$ m/s² ke kanan.
:::

:::cek
Lemari es 60 kg didorong 150 N dengan arah $53^\circ$ di bawah garis mendatar. Dengan $\sin 53^\circ \approx 0{,}8$, gaya normal dari lantai …

- [ ] 480 N
- [ ] 600 N
- [ ] 750 N
- [x] 720 N

Petunjuk: Dorongan itu ikut menekan lemari ke lantai. Berapa bagian tegaknya?
Pembahasan: Bagian tegaknya $150 \times 0{,}8 = 120$ N ke bawah, jadi $N = 600 + 120 = 720$ N.
:::
