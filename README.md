# 📂 Bulk File Organizer

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)

A simple Python automation script that scans a folder and automatically organizes files into categorized subfolders based on file extensions.

## Features

- Sort files by extension
- Supports 15+ file types
- Dry-run mode
- Detailed logging
- Error handling
- Automatic folder creation

---

## Categories

| Category | Extensions |
|-----------|------------|
| Images | .jpg .jpeg .png .gif .bmp .svg |
| Documents | .pdf .doc .docx .txt .xlsx .pptx |
| Videos | .mp4 .avi .mov .mkv |
| Audio | .mp3 .wav .flac |
| Code | .py .js .html .css .java .cpp .c .json |
| Archives | .zip .rar .7z .tar |

---

## Installation

### 1. Clone Repository

```bash
git clone <repository-url>
cd day-03-file-organizer
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / macOS

```bash
source venv/bin/activate
```

---

## Usage

### Dry Run Mode

Preview actions without moving files.

```bash
python organizer.py --source ./downloads --dry-run
```

Example Output:

```text
[DRY RUN] Would move photo.jpg to Images/
[DRY RUN] Would move report.pdf to Documents/
```

---

### Normal Mode

Actually move files into categorized folders.

```bash
python organizer.py --source ./downloads
```

Example:

Before:

```text
downloads/
├── photo.jpg
├── report.pdf
├── script.py
```

After:

```text
downloads/
├── Images/
│   └── photo.jpg
├── Documents/
│   └── report.pdf
├── Code/
│   └── script.py
```

---

## Logging

All activity is logged to:

```text
organizer.log
```

Example log:

```text
2026-06-15 10:00:00 - INFO - Moved photo.jpg -> Images/
2026-06-15 10:00:01 - INFO - Moved report.pdf -> Documents/
```

---

## Error Handling

Handles:

- PermissionError
- FileNotFoundError
- Unexpected exceptions

---

## Summary Output

At completion:

```text
==================================================
SUMMARY
Files moved: 12
Files skipped: 3
Errors: 0
==================================================
```

---

## Skills Practiced

- argparse
- pathlib
- os.scandir()
- shutil.move()
- logging
- try/except
- virtual environments
- automation scripting

---

## License

MIT License