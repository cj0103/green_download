# GreenDownloader - Green Download Manager

<div align="center">

![GreenDownloader](https://img.shields.io/badge/Windows-10/11-blue?logo=windows)
![Python](https://img.shields.io/badge/Python-3.6+-green?logo=python)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Version](https://img.shields.io/badge/Version-1.0.0-orange)

A lightweight Windows green download tool with resume support and multi-task management.

[English](README.md) | [简体中文](README_CN.md)

</div>

---

## ✨ Features

- ✅ **Resume Support** - Pause and resume downloads without losing progress
- ✅ **Multi-Task** - Download multiple files simultaneously (default: 3 concurrent)
- ✅ **Green Software** - No installation required, just run the exe
- ✅ **Task Management** - Start, pause, delete, retry tasks
- ✅ **Auto-Save** - Automatically saves task status on exit
- ✅ **Simple UI** - Graphical interface, easy to use

---

## 📦 Installation

### Option 1: Download exe (Recommended)

Go to [Releases](https://github.com/cj0103/green_download/releases) page and download the latest `GreenDownloader.exe`

### Option 2: Run from Source

```bash
# Clone the repository
git clone https://github.com/cj0103/green_download.git
cd GreenDownloader

# Run the program
python green_downloader.py
```

### Option 3: Build exe Yourself

```bash
# Install dependencies
pip install -r requirements.txt

# Build exe
pyinstaller --onefile --noconsole --name "GreenDownloader" green_downloader.py

# Generated exe is in dist/GreenDownloader.exe
```

---

## 🚀 Usage

### Basic Operations

1. **Create New Download**
   - Click "New Task" button
   - Enter download URL (HTTP/HTTPS supported)
   - Choose save location
   - Click "OK" to start download

2. **Manage Tasks**
   - Select a task and click "Pause" to pause download
   - Click "Start" to resume
   - Click "Delete" to remove task

3. **Resume Downloads**
   - Re-opening the program automatically restores tasks
   - Supports pause/resume functionality

### Interface

```
┌─────────────────────────────────────────────────────┐
│  GreenDownloader                              ─ □ x│
├─────────────────────────────────────────────────────┤
│  [New Task] [Start] [Pause] [Delete] [Clear Done]  │
├─────────────────────────────────────────────────────┤
│  Filename    │ Size    │ Progress │ Speed    │Status│
│  ─────────────────────────────────────────────────  │
│  test.zip    │ 100 MB  │ 45%      │ 2.5 MB/s │Active│
│  document.pdf│ 5.2 MB  │ 100%     │ --       │Done  │
├─────────────────────────────────────────────────────┤
│  Downloading (2/3)                                  │
└─────────────────────────────────────────────────────┘
```

---

## 📝 Project Structure

```
GreenDownloader/
├── green_downloader.py    # Main program
├── requirements.txt       # Python dependencies
├── README.md              # Project readme (English)
├── README_CN.md           # Project readme (Chinese)
├── LICENSE                # MIT License
└── .gitignore             # Git ignore configuration
```

---

## 🔧 Tech Stack

- **Language**: Python 3.6+
- **GUI**: tkinter (Built-in)
- **Network**: urllib (Built-in)
- **Packaging**: PyInstaller

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork this project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- Thanks to all contributors
- Built with Python tkinter

---

## 📧 Contact

- Home page: https://github.com/cj0103/green_download
- Issues: https://github.com/cj0103/green_download/issues

---

<div align="center">

**If this project helps you, please ⭐ Star to support!**

</div>
