<div align="center">

<img src="assets/banner.svg" alt="LensaTeks" width="100%">

**Aplikasi OCR sederhana ala Google Lens: ambil teks dari kamera atau gambar, lalu salin.**

![Python](https://img.shields.io/badge/Python-3.10-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![PaddleOCR](https://img.shields.io/badge/PaddleOCR-2.x-0062B0)
![License](https://img.shields.io/badge/License-MIT-green)

</div>

## ✨ Fitur

- 📷 Ambil foto langsung dari kamera
- 📁 Unggah gambar PNG, JPG, atau JPEG
- 🇮🇩 Model OCR Bahasa Indonesia, dengan cadangan model bawaan
- 🎚️ Ambang *confidence* yang bisa diatur
- 📋 Salin hasil teks sekali klik
- ⏱️ Menampilkan jumlah baris dan waktu proses

## 🚀 Cara Menjalankan

```bash
git clone https://github.com/Faris-IT/lensa-teks.git
cd lensa-teks

python -m venv venv
# Windows: venv\Scripts\activate
# Linux/macOS: source venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

Buka `http://localhost:8501`. Saat pertama dijalankan, model OCR akan diunduh sehingga perlu koneksi internet.

## 🧭 Cara Pakai

1. Pilih **Kamera** atau **Upload File**.
2. Masukkan gambar yang berisi teks.
3. Klik **Ekstrak Teks**.
4. Salin hasilnya lewat ikon di pojok kotak teks.

## 📂 Struktur Proyek

```
lensa-teks/
├── app.py             # Aplikasi utama
├── optimasi.py        # Opsional: pengaturan thread untuk CPU AMD
├── requirements.txt
└── assets/banner.svg
```

## 💡 Tips

Gunakan pencahayaan yang cukup dan pastikan teks terlihat tajam.

## 🗺️ Rencana Pengembangan

- [ ] Unduh hasil sebagai file `.txt`
- [ ] Dukungan PDF
- [ ] Pra-pemrosesan gambar untuk foto yang buram

## 👨‍💻 Pembuat

**Muhammad Faris**, [@Faris-IT](https://github.com/Faris-IT)

## 📄 Lisensi

[MIT](LICENSE)
