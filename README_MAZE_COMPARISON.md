# 🌍 PENJELASAN ALGORITMA: POV GLOBAL (Pathfinding)

Dokumen ini menjelaskan logika matematika dan alasan pemilihan algoritma untuk perbandingan pencarian jalur dengan peta lengkap (God's Eye View).

---

## 1. MENGAPA SAYA MEMILIH POV GLOBAL?
Saya menggunakan perspektif ini untuk menguji **efisiensi komputasi**. Di sini tantangannya adalah memproses data peta yang sudah lengkap secepat mungkin (seperti GPS atau Game NPC).

---

## 2. ALGORITMA UTAMA PILIHAN SAYA: JPS (Jump Point Search) 🏆

Saya memilih **JPS** sebagai algoritma terbaik dan utama dalam simulasi ini.

### Alasan Memilih JPS:
Banyak referensi merekomendasikan **A\*** sebagai algoritma pathfinding standar. Namun, saya memilih JPS karena untuk kasus **Grid Map (Map Kotak-kotak)**, A* sebenarnya melakukan banyak pekerjaan sia-sia.

### Bagaimana JPS Bekerja? (Logika "Melompat")
1.  **Lurus Terus:** Jika JPS sedang jalan lurus di lorong, dia tidak akan berhenti di setiap kotak untuk berpikir. Dia akan "meluncur" terus sampai mentok (tembok) atau sampai ada belokan.
2.  **Kenali Titik Penting (Jump Point):** JPS hanya berhenti berpikir jika dia menemukan "Titik Lompat" (Jump Point), yaitu:
    - Persimpangan jalan.
    - Sudut tembok (di mana dia harus belok agar tidak nabrak).
    - Garis Finish.
3.  **Hubungkan Titik:** Setelah menemukan titik-titik penting ini, JPS tinggal menarik garis lurus di antaranya.

*Analogi:* Bayangkan Anda menyetir di jalan tol lurus. A* itu seperti supir yang ngerem setiap 10 meter untuk ngecek GPS. JPS itu seperti supir yang gas terus dan baru ngecek GPS pas lihat plang pintu keluar tol.

---

## 3. ALGORITMA PEMBANDING

Saya menyertakan dua algoritma lain hanya sebagai **pembanding** untuk membuktikan kehebatan JPS.

### A. A* (A-STAR) - Sebagai Benchmark
A* adalah algoritma "Cerdas tapi Waspada". Dia menggunakan rumus **F = G + H**.

### Bagaimana A* Bekerja?
1.  **Hitung G (Masa Lalu):** "Sudah berapa langkah saya jalan dari Start?"
2.  **Hitung H (Masa Depan):** "Kira-kira berapa langkah lagi ke Finish?" (Tebakan garis lurus).
3.  **Jumlahkan (F):** A* menjumlahkan keduanya (G+H).
4.  **Pilih Jalur:** Dia akan selalu melangkah ke kotak yang punya nilai F terkecil.
5.  **Revisi:** Jika ternyata jalan itu buntu, dia balik lagi ke persimpangan sebelumnya dan coba jalan lain yang nilai F-nya terkecil kedua.

### B. GREEDY BEST-FIRST - Sebagai Pembanding "Kecepatan Semu"
Greedy adalah algoritma "Nafsu Tinggi". Dia kebalikan dari Dijkstra.

### Bagaimana Greedy Bekerja?
1.  **Cuma Lihat H:** Dia HANYA peduli "Berapa jarak ke Finish?".
2.  **Lupakan G:** Dia TIDAK peduli sudah berapa jauh dia berjalan atau muter-muter.
3.  **Gas Terus:** Dia akan selalu pilih kotak yang (secara visual) terlihat paling dekat dengan Finish.
4.  **Masalah:** Karena cuma lihat finish, dia sering "tertipu". Dia bisa lari kencang ke arah tembok besar, lalu bingung menyusuri tembok itu panjang-lebar, padahal mungkin ada jalan putar yang lebih efisien di belakangnya.

---

## 4. KESIMPULAN

Kesimpulannya, dalam simulasi POV Global ini, **JPS adalah juara mutlak**.

- Ia memiliki **ketelitian A\***.
- Ia memiliki **kecepatan Greedy**.
- Ia menghapus kelemahan dari kedua algoritma tersebut.

Itulah alasan kenapa untuk Grid-based Pathfinding, saya menetapkan JPS sebagai solusi terbaik di atas A*.
