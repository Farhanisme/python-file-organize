# 🧹 Python File Organizer (Interactive CLI)

[![Python Version](https://img.shields.io/badge/python-3.7%2B-blue.svg)](https://www.python.org/)
[![Tool: Questionary](https://img.shields.io/badge/tool-questionary-orange.svg)](https://github.com/tmbo/questionary)

Alat otomatisasi berbasis CLI yang cerdas untuk merapikan folder berantakan dalam hitungan detik. Mengelompokkan file berdasarkan ekstensi ke dalam kategori yang terorganisir dengan antarmuka terminal yang interaktif.

---

## ✨ Fitur Unggulan

- 🎨 **Antarmuka Interaktif**: Menggunakan `questionary` untuk pengalaman memilih kategori dengan navigasi panah dan spasi (seperti CLI modern).
- 📂 **Organisasi Rekursif**: Mampu menelusuri sub-folder secara mendalam untuk menarik file ke folder kategori utama.
- 🛡️ **Penanganan Konflik**: Secara otomatis mendeteksi file dengan nama yang sama dan menambahkan *timestamp* unik untuk mencegah penimpaan data.
- 🧹 **Smart Cleanup**: Fitur opsional untuk menghapus folder lama yang kosong setelah proses pengorganisasian selesai.
- ⚙️ **Kategorisasi Luas**: Mendukung Gambar, Dokumen, Arsip, Executable, Audio, dan Video secara default.

---

## 🛠️ Tech Stack

- **Bahasa**: [Python 3.x](https://www.python.org/)
- **Library CLI**: [Questionary](https://github.com/tmbo/questionary) (untuk input interaktif)
- **Modul Standar**: 
  - `os` & `shutil` (Manajemen file dan direktori)
  - `time` (Timestamping & delay)

---

## 📁 Struktur Proyek

```text
python-file-organize/
├── organizer.py        # Skrip utama aplikasi
└── readme.md           # Dokumentasi proyek

```

---

## 🚀 Memulai (Getting Started)

### Prasyarat
- Pastikan Anda sudah menginstal **Python 3.7** atau versi yang lebih baru.

### Instalasi
1. Clone repository ini:
   ```bash
   git clone https://github.com/Farhanisme/python-file-organize.git
   cd python-file-organize
   ```

2. Instal dependensi yang dibutuhkan:
   ```bash
   pip install questionary
   ```

### Penggunaan
1. Jalankan skrip:
   ```bash
   python organizer.py
   ```
2. Masukkan path lengkap folder yang ingin dirapikan (Contoh: `C:\Users\Downloads\MessyFolder`).
3. Pilih kategori yang ingin dipindahkan menggunakan **Tombol Panah** dan **Spasi**. Tekan **Enter** untuk memulai.
4. Konfirmasi penghapusan folder lama jika ditawarkan di akhir proses.

---

## 📋 Kategorisasi File

| Kategori | Ekstensi yang Didukung |
| :--- | :--- |
| **Images** | .jpg, .jpeg, .png, .gif, .bmp, .svg |
| **Documents** | .pdf, .docx, .txt, .xlsx, .pptx, .csv, dll. |
| **Archives** | .zip, .rar, .7z, .tar, .gz |
| **Audio** | .mp3, .wav, .aac, .m4a |
| **Videos** | .mp4, .mkv, .avi, .mov |
| **Executables** | .exe, .msi |

---

## 🤝 Kontribusi

Kontribusi selalu terbuka! Jika Anda memiliki saran fitur atau menemukan bug, silakan:
1. Fork repository ini.
2. Buat branch fitur baru (`git checkout -b fitur/FiturKeren`).
3. Commit perubahan Anda (`git commit -m 'Menambah fitur keren'`).
4. Push ke branch (`git push origin fitur/FiturKeren`).
5. Buka Pull Request.

---

