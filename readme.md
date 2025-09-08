# Python File Organizer 🧹

A simple yet powerful Python script to automatically organize the files in any folder on your computer. It sorts files into categorized subfolders (like `Images`, `Documents`, `Archives`) based on their file extension, turning a messy folder into a clean and tidy one in seconds.

This project is perfect for anyone looking to automate repetitive tasks and is a great example of how Python can be used for practical, everyday utility.

## Features
-   **Organize Any Folder**: Unlike scripts hardcoded for "Downloads," this tool asks for the folder you want to clean.
-   **Smart Categorization**: Uses a dictionary to map file extensions to specific folder names.
-   **Fully Customizable**: Easily add new file types, change extensions, or rename category folders by editing one simple dictionary.
-   **Safe Operation**: Automatically creates category folders if they don't exist and only moves files, never folders.
-   **No Dependencies**: Uses only Python's built-in libraries, so no `pip install` is needed!
-   **Cross-Platform**: Works on Windows, macOS, and Linux.

---

## 🚀 Setup and Usage

Getting this script running is incredibly simple as it requires no external libraries.

### Step 1: Get the Project Files
Clone this repository to your local machine using Git, or simply download the `organizer_generalized.py` file.
```bash
git clone [https://github.com/your-username/python-file-organizer.git](https://github.com/your-username/python-file-organizer.git)
cd python-file-organizer
```

### Step 2: How to Run the Organizer
The script is interactive. You run it, and it will ask you for the path to the folder you want to organize.

1.  **Open a Terminal** (Command Prompt, PowerShell, or Terminal on macOS/Linux).

2.  **Navigate to the project directory** where you saved the script.
    ```bash
    # Example:
    cd C:\Users\YourName\Documents\python-file-organizer
    ```

3.  **Run the script** using Python.
    ```bash
    python organizer_generalized.py
    ```

4.  **Provide the Folder Path**. The script will now prompt you with:
    ```
    Masukkan path lengkap ke folder yang ingin diorganisir:
    ```
    You now need to copy the path of the folder you want to clean and paste it here.

    ---
    #### **How to Easily Copy a Folder Path:**

    * **On Windows 10/11:**
        1.  Open File Explorer and navigate to the folder you want to organize. **Do not go inside it.**
        2.  Hold down the **Shift** key and **Right-click** on the folder.
        3.  Select **"Copy as path"** from the context menu. This copies the full path to your clipboard, including quotes.
        
        
    * **On macOS:**
        1.  Navigate to the folder in Finder.
        2.  **Right-click** on the folder.
        3.  Hold down the **Option (⌥)** key, and you will see "Copy as Pathname" in the menu. Click it.

    ---

5.  **Paste the Path and Press Enter**. Go back to your terminal, paste the path you copied, and press Enter.

    > **⚠️ Windows Tip**: When you paste the path, it might include double quotes (e.g., `"C:\Users\YourName\Desktop\Messy-Folder"`). **You must delete the quotes** before pressing Enter, so it looks like this: `C:\Users\YourName\Desktop\Messy-Folder`.

    The script will now begin the organization process.

---

## 🎯 Expected Result

Once you run the script, you'll see a real-time log in your terminal showing what the script is doing.

**Terminal Output Example:**
```
Memulai pengorganisasian folder: C:\Users\YourName\Desktop\Test-Folder

Membuat folder baru: Images
Memindahkan 'holiday_photo.png' -> ke folder 'Images'
Membuat folder baru: Documents
Memindahkan 'project_report.pdf' -> ke folder 'Documents'
Memindahkan 'project_data.xlsx' -> ke folder 'Documents'
Membuat folder baru: Archives
Memindahkan 'old_files.zip' -> ke folder 'Archives'

✅ Pengorganisasian selesai!
```

**Folder Structure Transformation:**

* **Before:**
    ```
    - Test-Folder/
      |-- holiday_photo.png
      |-- project_report.pdf
      |-- project_data.xlsx
      |-- old_files.zip
    ```

* **After:**
    ```
    - Test-Folder/
      |-- Images/
      |   |-- holiday_photo.png
      |-- Documents/
      |   |-- project_report.pdf
      |   |-- project_data.xlsx
      |-- Archives/
      |   |-- old_files.zip
    ```

---

## 🔧 Customization

You can easily teach the script to recognize new file types!

Open the `organizer_generalized.py` file and find the `file_mappings` dictionary. You can add new categories or add new extensions to existing ones.

**Example: Adding a category for "Code":**
```python
file_mappings = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Archives": [".zip", ".rar"],
    "Code": [".py", ".js", ".html", ".css"],  # <-- New Category Added
    # ... and so on
}
```
Save the file, and the next time you run the script, it will know how to organize your code files!