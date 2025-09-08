import os
import shutil
import time

# --- Langkah 1: Minta Path Folder dari Pengguna ---
folder_path = input("Masukkan path lengkap ke folder yang ingin diorganisir: ")

# --- Validasi: Periksa apakah path yang diberikan valid ---
if not os.path.isdir(folder_path):
    print(f"❌ Error: Path '{folder_path}' tidak ditemukan atau bukan sebuah folder.")
else:
    # --- Langkah 2: Buat Aturan Kategori File ---
    file_mappings = {
        "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
        "Documents": [".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt", ".csv"],
        "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
        "Executables": [".exe", ".msi"],
        "Audio": [".mp3", ".wav", ".aac"],
        "Videos": [".mp4", ".mkv", ".avi", ".mov"]
    }

    print(f"\nMemulai pengorganisasian folder: {folder_path}\n")
    time.sleep(2)

    # --- Langkah 3: Baca Semua File dan Pindahkan ---
    try:
        for filename in os.listdir(folder_path):
            source_path = os.path.join(folder_path, filename)

            if os.path.isdir(source_path):
                continue

            file_ext = os.path.splitext(filename)[1].lower()
            destination_folder_name = "Others"
            
            for folder_name, extensions in file_mappings.items():
                if file_ext in extensions:
                    destination_folder_name = folder_name
                    break
            
            dest_folder_path = os.path.join(folder_path, destination_folder_name)

            if not os.path.exists(dest_folder_path):
                os.makedirs(dest_folder_path)
                print(f"Membuat folder baru: {destination_folder_name}")

            shutil.move(source_path, os.path.join(dest_folder_path, filename))
            print(f"Memindahkan '{filename}' -> ke folder '{destination_folder_name}'")

        print("\n✅ Pengorganisasian selesai!")

    except Exception as e:
        print(f"❌ Terjadi error saat proses pemindahan: {e}")