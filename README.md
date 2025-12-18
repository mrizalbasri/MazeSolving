# 🎯 Maze Pathfinding Algorithms - Dual Perspective

## 📖 Overview
Proyek ini mengimplementasikan dan membandingkan **6 algoritma pencarian jalur** dalam maze melalui **2 perspektif berbeda**:

1. **🐭 POV Tikus (First-Person)** - `maze_learning.py`
2. **🌍 POV Global (God's Eye View)** - `maze_full_comparison.py`

---

## 🎭 Dua Perspektif

### 🐭 **POV Tikus** - Learning Agent
**File:** `maze_learning.py`

**Konsep:**
- Tikus **TIDAK TAHU** struktur maze
- Hanya bisa melihat area sekitar (Fog of War)
- **BELAJAR** dari eksplorasi
- Memory persisten antar run

**Algoritma:**
- Adaptive (Flood Fill)
- Pledge
- Tremaux

**Use Case:** Robot fisik, Micromouse, Reinforcement Learning

📄 **[Baca README Lengkap](README_MAZE_LEARNING.md)**

---

### 🌍 **POV Global** - Pathfinding
**File:** `maze_full_comparison.py`

**Konsep:**
- Algoritma **TAHU SEMUA** (posisi start, goal, tembok)
- Mencari jalur optimal secara matematis
- Perbandingan 3 algoritma bersamaan

**Algoritma:**
- A\* (A-Star)
- Greedy Best-First
- JPS (Jump Point Search)

**Use Case:** Game, GPS, Robotika dengan sensor lengkap

📄 **[Baca README Lengkap](README_MAZE_COMPARISON.md)**

---

## 🚀 Quick Start

### Instalasi
```bash
pip install pygame
```

### Menjalankan POV Tikus
```bash
python maze_learning.py
```

### Menjalankan POV Global
```bash
python maze_full_comparison.py
```

---

## 📊 Perbandingan Algoritma

### POV Tikus (Learning)
| Algoritma | Optimal? | Learning? | Kompleksitas |
|-----------|----------|-----------|--------------|
| **Adaptive** | ✅ Ya (setelah learning) | ✅ Ya | Tinggi |
| **Pledge** | ❌ Tidak | ❌ Tidak | Rendah |
| **Tremaux** | ❌ Tidak | ❌ Tidak | Rendah |

### POV Global (Pathfinding)
| Algoritma | Optimal? | Kecepatan | Nodes Explored |
|-----------|----------|-----------|----------------|
| **JPS** | ✅ Ya | ⭐⭐⭐⭐⭐ | Sangat Sedikit |
| **A\*** | ✅ Ya | ⭐⭐⭐ | Sedang |
| **Greedy** | ❌ Tidak | ⭐⭐⭐⭐ | Banyak |

---

## 🏆 Algoritma Terbaik?

### Untuk Robot Fisik (Limited Sensors)
**Winner:** **Adaptive (Flood Fill)** 🥇
- Belajar dari pengalaman
- Optimal setelah beberapa run
- Digunakan di kompetisi Micromouse

### Untuk Aplikasi dengan Complete Information
**Winner:** **JPS (Jump Point Search)** 🥇
- Optimal + Sangat Cepat
- Ideal untuk grid besar
- Modern & Efficient

**Runner-up:** **A\*** 🥈
- Standar industri
- Bekerja di semua jenis graph
- Balance optimal-efisien

---

## 📁 Struktur File

```
UAS/
├── maze_learning.py              # POV Tikus
├── maze_full_comparison.py       # POV Global
├── README.md                      # File ini (Overview)
├── README_MAZE_LEARNING.md        # Dokumentasi POV Tikus
├── README_MAZE_COMPARISON.md      # Dokumentasi POV Global
└── PENJELASAN_ALGORITMA.md        # Analisis mendalam semua algoritma
```

---

## 🎯 Tujuan Pembelajaran

Proyek ini mendemonstrasikan:

### 1. **Perbedaan Fundamental**
- **Learning Agent** vs **Pathfinding Algorithm**
- **Partial Information** vs **Complete Information**
- **Trial-Error** vs **Mathematical Optimization**

### 2. **Trade-offs**
- **Optimal** vs **Fast**
- **Simple** vs **Efficient**
- **Memory** vs **Computation**

### 3. **Real-world Applications**
- Robotika (Micromouse, Vacuum Cleaner)
- Game Development (NPC pathfinding)
- GPS Navigation
- AI & Machine Learning

---

## 🎮 Fitur Utama

### maze_learning.py
- ✅ Fog of War (Limited Vision)
- ✅ Memory Persistent
- ✅ Learning Visualization (angka di lantai)
- ✅ 3 Algoritma Learning
- ✅ Improvement Tracking
- ✅ Fullscreen Support

### maze_full_comparison.py
- ✅ Side-by-side Comparison
- ✅ Real-time Animation
- ✅ Performance Metrics
- ✅ Efficiency Calculation
- ✅ Mouse Traversal Animation
- ✅ Fullscreen Support

---

## 📚 Dokumentasi Lengkap

### Untuk Pengguna
- 📄 [README POV Tikus](README_MAZE_LEARNING.md) - Cara pakai maze_learning.py
- 📄 [README POV Global](README_MAZE_COMPARISON.md) - Cara pakai maze_full_comparison.py

### Untuk Pembelajaran
- 📄 [Penjelasan Algoritma](PENJELASAN_ALGORITMA.md) - Analisis mendalam, kelebihan/kekurangan, use case

---

## 🔧 Konfigurasi

### Maze Settings (Kedua Program)
```python
ROWS, COLS = 25, 25      # Ukuran maze (bisa diubah)
CELL_SIZE = 12-15        # Ukuran cell (pixels)
```

### Window Settings
```python
WIDTH, HEIGHT = 1100, 700  # Ukuran window
# Tekan F11 untuk fullscreen
```

---

## 🧪 Eksperimen yang Disarankan

### 1. **Uji Learning (POV Tikus)**
1. Jalankan `maze_learning.py`
2. Pilih **Adaptive**
3. Jalankan Run #1 → Catat steps
4. Tekan **New Run (R)**
5. Jalankan Run #2 → Bandingkan steps
6. **Hasil:** Run #2 harusnya 30-50% lebih cepat!

### 2. **Uji Optimalitas (POV Global)**
1. Jalankan `maze_full_comparison.py`
2. Tekan **Start (S)**
3. Lihat kolom "Optimal" di tabel
4. **Hasil:** JPS & A\* selalu optimal, Greedy tidak

### 3. **Uji Efisiensi (POV Global)**
1. Lihat kolom "Nodes Explored"
2. **JPS:** Paling sedikit (hanya jump points)
3. **A\*:** Sedang
4. **Greedy:** Banyak (sering salah jalan)

### 4. **Bandingkan POV**
1. Jalankan maze yang sama di kedua program
2. Bandingkan:
   - **POV Tikus:** Proses learning, trial-error
   - **POV Global:** Langsung optimal, tidak ada learning

---

## 💡 Kesimpulan

### Kapan Menggunakan POV Tikus?
- ✅ Robot dengan sensor terbatas
- ✅ Butuh pembelajaran adaptif
- ✅ Maze yang sama dijalankan berulang kali
- ✅ Simulasi AI/RL

### Kapan Menggunakan POV Global?
- ✅ Punya peta lengkap (GPS, game)
- ✅ Butuh jalur optimal seketika
- ✅ Tidak ada waktu untuk learning
- ✅ Aplikasi real-time

---

## 🎓 Kontribusi Akademis

Proyek ini cocok untuk:
- 📖 Tugas Algoritma & Struktur Data
- 📖 Tugas Kecerdasan Buatan (AI)
- 📖 Proyek Robotika
- 📖 Penelitian Pathfinding

---

## 🐛 Troubleshooting

**Q: Program tidak jalan?**
```bash
pip install pygame
python --version  # Pastikan Python 3.8+
```

**Q: Window terlalu besar?**
- Tekan **F11** untuk fullscreen
- Atau resize manual

**Q: Ingin maze lebih besar?**
- Edit `ROWS, COLS` di code
- Sesuaikan `CELL_SIZE` agar muat di layar

---

## 📞 Support

Jika ada pertanyaan atau bug:
1. Baca dokumentasi lengkap di README masing-masing
2. Cek PENJELASAN_ALGORITMA.md untuk teori
3. Eksperimen dengan konfigurasi berbeda

---

## 🏅 Credits

**Teknologi:**
- Python 3.12
- Pygame 2.6.1

**Referensi:**
- Micromouse Competition
- AI: A Modern Approach (Russell & Norvig)
- Jump Point Search Paper (Harabor & Grastien, 2011)

**Author:** [Nama Anda]  
**Tanggal:** 17 Desember 2025  
**Lisensi:** Educational Use

---

## 🎯 Next Steps

1. ✅ Baca [README POV Tikus](README_MAZE_LEARNING.md)
2. ✅ Baca [README POV Global](README_MAZE_COMPARISON.md)
3. ✅ Jalankan kedua program
4. ✅ Lakukan eksperimen
5. ✅ Baca [Penjelasan Algoritma](PENJELASAN_ALGORITMA.md) untuk analisis mendalam

---

**Happy Pathfinding! 🐭🌍🎯**
