# 👋 Sensor Jari Cerdas (Smart Finger Counter)
Aplikasi penghitung jari real-time menggunakan Computer Vision yang dapat mendeteksi jumlah jari yang terangkat dan memberikan feedback suara dalam Bahasa Indonesia.

## 🌟 Fitur

- ✅ Deteksi tangan real-time menggunakan MediaPipe
- ✅ Penghitungan jari otomatis (0-5 jari)
- ✅ Text-to-Speech dalam Bahasa Indonesia
- ✅ Stabilitas deteksi untuk menghindari false positive
- ✅ Visual feedback dengan landmark tangan
- ✅ Interface yang user-friendly
- ✅ Performa optimal dengan threading

## 🎥 Demo

<!-- Tambahkan gif atau video demo di sini -->
```
Tunjukkan jari Anda → Program mendeteksi → Suara mengucapkan angka
```

## 🛠️ Teknologi yang Digunakan

- **Python 3.7+** - Bahasa pemrograman utama
- **OpenCV** - Computer vision dan pemrosesan gambar
- **MediaPipe** - Hand tracking dan landmark detection
- **gTTS** - Google Text-to-Speech untuk suara
- **Playsound** - Audio playback

## 📋 Prasyarat

Pastikan Anda sudah menginstall:
- Python 3.7 atau lebih tinggi
- Webcam yang berfungsi
- Koneksi internet (untuk pertama kali generate audio)

## 🚀 Instalasi

### 1. Clone Repository

```bash
git clone https://github.com/username/sensor-jari-cerdas.git
cd sensor-jari-cerdas
```

### 2. Install Dependencies

```bash
pip install opencv-python mediapipe gtts playsound
```

Atau menggunakan requirements.txt:

```bash
pip install -r requirements.txt
```

### 3. Jalankan Program

```bash
python finger_counter.py
```

## 💡 Cara Penggunaan

1. **Jalankan program** - Kamera akan otomatis aktif
2. **Posisikan tangan** - Tunjukkan tangan Anda ke kamera (jarak 30-50 cm)
3. **Angkat jari** - Angkat 0 sampai 5 jari
4. **Dengarkan suara** - Program akan mengucapkan jumlah jari yang terdeteksi
5. **Keluar** - Tekan tombol `q` untuk keluar

## 📸 Screenshot

<!-- Tambahkan screenshot di sini -->
```
┌─────────────────────────────────┐
│  📹 Kamera View                 │
│  ┌──────────────────────────┐  │
│  │  Jumlah Jari: 3          │  │
│  │  Tekan 'q' untuk keluar  │  │
│  └──────────────────────────┘  │
│  [Hand Landmarks Visualization] │
└─────────────────────────────────┘
```

## ⚙️ Konfigurasi

Anda dapat menyesuaikan parameter di dalam class `FingerCounter`:

```python
# Jumlah tangan maksimal yang dideteksi
max_num_hands=1

# Confidence threshold untuk deteksi
min_detection_confidence=0.7

# Confidence threshold untuk tracking
min_tracking_confidence=0.7

# Jumlah frame untuk stabilitas
stability_threshold=5
```

## 🔧 Troubleshooting

### Kamera tidak terdeteksi
```python
# Coba ganti index kamera di line:
cap = cv2.VideoCapture(0)  # Ganti 0 dengan 1, 2, dst.
```

### Error saat memutar suara
- Pastikan speaker/audio output berfungsi
- Install ulang playsound: `pip install playsound==1.2.2`

### Deteksi tidak akurat
- Pastikan pencahayaan ruangan cukup terang
- Gunakan background yang kontras dengan warna kulit
- Jaga jarak tangan 30-50 cm dari kamera

### File audio tidak terhapus otomatis
File `angka_0.mp3` sampai `angka_5.mp3` akan otomatis dihapus saat program ditutup. Jika tidak terhapus, Anda bisa menghapusnya secara manual.

## 📁 Struktur Project

```
sensor-jari-cerdas/
│
├── finger_counter.py      # File utama program
├── requirements.txt       # Dependencies
├── README.md             # Dokumentasi
└── .gitignore           # Git ignore file
```

## 🤝 Kontribusi

Kontribusi sangat diterima! Jika Anda ingin berkontribusi:

1. Fork repository ini
2. Buat branch baru (`git checkout -b feature/AmazingFeature`)
3. Commit perubahan Anda (`git commit -m 'Add some AmazingFeature'`)
4. Push ke branch (`git push origin feature/AmazingFeature`)
5. Buat Pull Request

## 📝 To-Do List

- [ ] Tambahkan dukungan untuk gesture lainnya
- [ ] Multi-language support
- [ ] GUI dengan Tkinter/PyQt
- [ ] Mode pembelajaran untuk anak-anak
- [ ] Export hasil deteksi ke CSV
- [ ] Deteksi gesture dinamis (gerakan tangan)

## 🐛 Known Issues

- Deteksi ibu jari kadang kurang akurat pada posisi tertentu
- Perlu koneksi internet saat pertama kali menjalankan (untuk generate audio)

## 📄 Lisensi

Distributed under the MIT License. See `LICENSE` for more information.

## 👨‍💻 Author

**Nama Anda**
- GitHub: [Aksan-12](https://github.com/Aksan-12)
- Email: calongamer789@gmail.com

## 🙏 Acknowledgments

- [MediaPipe](https://google.github.io/mediapipe/) - Hand tracking solution
- [OpenCV](https://opencv.org/) - Computer vision library
- [gTTS](https://gtts.readthedocs.io/) - Google Text-to-Speech

## 📞 Support

Jika Anda menemukan bug atau memiliki pertanyaan, silakan buat [Issue](https://github.com/username/sensor-jari-cerdas/issues) baru.

---

⭐ Jangan lupa berikan star jika project ini bermanfaat!

**Made with ❤️ in Indonesia**
