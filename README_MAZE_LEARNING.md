# 🐭 PENJELASAN ALGORITMA: POV TIKUS (Learning Agent)

Dokumen ini menjelaskan logika dan alasan pemilihan algoritma untuk simulasi tikus yang memiliki penglihatan terbatas (Fog of War).

---

## 1. ALASAN PEMILIHAN POV INI
Saya memilih perspektif "POV Tikus" untuk mensimulasikan tantangan nyata robotika (**Micromouse**). Tujuannya adalah mendemonstrasikan bagaimana agen cerdas **belajar dari nol** (Zero-Shot Learning) tanpa memiliki peta sebelumnya.

---

## 2. ANALISIS & CARA KERJA ALGORITMA

### A. ADAPTIVE (Flood Fill / Micromouse) ⭐ Utama
Algoritma ini adalah "otak" utama simulasi ini. Dipilih karena ini adalah standar dunia untuk robot Micromouse.

### Bagaimana Adaptive Bekerja?
1.  **Banjiri Peta (Flooding):** Bayangkan Finish adalah lubang air. Air akan mengalir ke seluruh maze.
    - Kotak Finish = kedalaman 0.
    - Kotak sebelahnya = kedalaman 1, dst.
    - Sampai ke Tikus (Start) = kedalaman 50.
2.  **Ikuti Arus:** Tikus hanya perlu berjalan dari angka besar (50) menuju angka kecil (49, 48...).
3.  **Kaget (Update):** Saat tikus jalan dan ternyata DONG! Nabrak tembok yang tidak ada di peta awal:
    - Tikus update peta di otak: "Ada tembok di sini!"
    - Tikus hitung ulang (banjir ulang) angkanya.
    - Jalur itu angkanya jadi naik drastis (karena buntu).
4.  **Putar Balik:** Karena angka di depan jadi besar, tikus otomatis cari jalur lain yang angkanya lebih kecil.

**Kenapa Dipilih:**
- Satu-satunya algoritma di sini yang bisa **BELAJAR** (Memory).
- Run 2 lebih cepat dari Run 1.

---

### B. PLEDGE ALGORITHM
Algoritma sederhana untuk robot "buta" tanpa kemampuan mengingat peta.

### Bagaimana Pledge Bekerja?
1.  **Maju Buta:** Pilih satu arah (misal Utara), jalan terus sampai nabrak tembok.
2.  **Tangan Kanan:** Pas nabrak, tempelkan tangan kanan ke tembok tersebut.
3.  **Susuri Tembok:** Jalan menyusuri lekuk-lekuk tembok (belok kiri/kanan ikutin tembok).
4.  **Hitung Sudut:** Sambil nyusur, hitung total derajat belokan (Kompas). Misal belok kanan (+90), belok kiri (-90).
5.  **Lepas:** Jika total sudut kembali ke 0 (menghadap Utara lagi) DAN jalan depan kosong, tikus lepas tangan dari tembok dan lari lurus lagi.

**Kenapa Dipilih:**
- Membuktikan bahwa tanpa memori pun, robot bisa keluar dari maze (walau lama).

---

### C. TREMAUX ALGORITHM
Algoritma "Hansel & Gretel" (Jejak Roti).

### Bagaimana Tremaux Bekerja?
1.  **Tandai Jalan:** Setiap kali lewat satu lorong, tikus kasih 1 coretan kapur di lantai.
2.  **Persimpangan Baru:** Kalau ketemu simpang yang belum ada coretan, masuk situ.
3.  **Persimpangan Bekas:** Kalau semua jalan sudah ada coretan, pilih yang coretannya paling sedikit (1 coretan).
4.  **Jalan Mati:** Begitu masuk jalan bekas (jadi 2 coretan), jalan itu dianggap "Haram/Buntu". Jangan lewat situ lagi.
5.  **Hasil:** Tikus tidak akan pernah muter-muter di lingkaran setan (infinite loop) karena pasti akan menutup jalan itu dengan 2 coretan.

**Kenapa Dipilih:**
- Metode klasik untuk eksplorasi menyeluruh (Depth First Search visual).

---

## 3. KESIMPULAN POV TIKUS

Dalam simulasi ini, Anda bisa melihat evolusi kecerdasan:
1.  **Pledge/Tremaux:** Hanya bereaksi saat menabrak (Reaktif).
2.  **Adaptive:** Merencanakan, mengingat, dan mengoptimalkan jalur (Kognitif).

Inilah alasan kenapa algoritma Adaptive menjadi juara di kompetisi robotika: kemampuan untuk mengubah "Kegagalan" (nabrak tembok) menjadi "Data" (memory) untuk masa depan.
