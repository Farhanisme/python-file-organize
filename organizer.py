import os
import shutil
import time
import questionary

# --- Langkah 1: Minta Path Folder dari Pengguna ---
folder_path = input("Masukkan path lengkap ke folder yang ingin diorganisir: ").strip().replace('"', '')

# --- Validasi: Periksa apakah path yang diberikan valid ---
if not os.path.isdir(folder_path):
    print(f"❌ Error: Path '{folder_path}' tidak ditemukan atau bukan sebuah folder.")
else:
    # --- Langkah 2: Buat Aturan Kategori File ---
    all_mappings = {
        "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
        "Documents": [".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt", ".csv"],
        "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
        "Executables": [".exe", ".msi"],
        "Audio": [".mp3", ".wav", ".aac", ".m4a"],
        "Videos": [".mp4", ".mkv", ".avi", ".mov"],
        "Others": [] # Untuk file yang tidak masuk kategori mana pun
    }

    # --- Langkah Baru: Seleksi Kategori Interaktif ---
    choices = list(all_mappings.keys())
    selected_categories = questionary.checkbox(
        "Pilih kategori yang ingin diorganisir (Gunakan SPASI untuk centang, ENTER untuk konfirmasi):",
        choices=choices,
        validate=lambda res: len(res) > 0 or "Pilih setidaknya satu kategori!"
    ).ask()

    if not selected_categories:
        print("Pengorganisasian dibatalkan.")
        exit()

    # Filter mapping berdasarkan pilihan pengguna
    file_mappings = {k: all_mappings[k] for k in selected_categories if k != "Others"}
    include_others = "Others" in selected_categories
    
    # Daftar folder tujuan agar tidak diproses ulang secara rekursif
    target_folders = list(all_mappings.keys())

    print(f"\nMemulai pengorganisasian folder: {folder_path}\n")
    time.sleep(1)

    folders_to_clean = set()

    # --- Langkah 3: Telusuri Semua File (Rekursif) dan Pindahkan ---
    try:
        for root, dirs, files in os.walk(folder_path, topdown=False):
            # Hindari masuk ke folder target utama
            if any(os.path.abspath(root).startswith(os.path.abspath(os.path.join(folder_path, d))) for d in target_folders):
                continue

            for filename in files:
                source_path = os.path.join(root, filename)
                
                # Mendapatkan ekstensi file
                file_ext = os.path.splitext(filename)[1].lower()
                destination_folder_name = None
                
                for folder_name, extensions in file_mappings.items():
                    if file_ext in extensions:
                        destination_folder_name = folder_name
                        break
                
                # Jika tidak ketemu kategori tapi user pilih "Others"
                if destination_folder_name is None and include_others:
                    destination_folder_name = "Others"

                # Jika kategori ini dipilih oleh user, pindahkan
                if destination_folder_name:
                    dest_folder_path = os.path.join(folder_path, destination_folder_name)

                    if not os.path.exists(dest_folder_path):
                        os.makedirs(dest_folder_path)
                        print(f"Membuat folder baru: {destination_folder_name}")

                    # Penanganan duplikasi nama file
                    dest_path = os.path.join(dest_folder_path, filename)
                    if os.path.exists(dest_path):
                        name, ext = os.path.splitext(filename)
                        timestamp = int(time.time())
                        dest_path = os.path.join(dest_folder_path, f"{name}_{timestamp}{ext}")

                    shutil.move(source_path, dest_path)
                    print(f"✅ Memindahkan '{filename}' -> '{destination_folder_name}'")
                    
                    # Catat folder asal untuk potensi pembersihan
                    if root != folder_path:
                        folders_to_clean.add(root)

        print("\n✅ Pemindahan file selesai!")

        # --- Fitur Baru: Hapus Folder Kosong ---
        if folders_to_clean:
            should_delete = questionary.confirm(
                "Apakah Anda ingin menghapus folder-folder lama yang sekarang sudah kosong?",
                default=False
            ).ask()

            if should_delete:
                print("\nMembersihkan folder kosong...")
                # Urutkan berdasarkan kedalaman (paling dalam dulu)
                for folder in sorted(list(folders_to_clean), key=len, reverse=True):
                    if os.path.exists(folder) and not os.listdir(folder):
                        try:
                            os.rmdir(folder)
                            print(f"🗑️ Menghapus folder kosong: {os.path.relpath(folder, folder_path)}")
                        except Exception as e:
                            print(f"⚠️ Gagal menghapus {folder}: {e}")
                print("✨ Pembersihan selesai!")

    except Exception as e:
        print(f"❌ Terjadi error saat proses: {e}")