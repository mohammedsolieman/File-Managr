# Python File Manager

## Description
A simple yet powerful command-line File Manager application built with Python. It allows users to browse directories and perform essential file operations directly from the terminal, with built-in safety features to prevent accidental data loss.

## Features
- **Browse Files:** Navigate through folders, view files and directories, and easily go back to the parent directory.
- **Create Folder:** Create new directories in the current path.
- **Delete:** Delete files or folders with a confirmation prompt. It also features a "Safe Delete" mode that asks for double confirmation before deleting non-empty folders.
- **Rename:** Rename existing files or folders safely. It prevents overwriting existing files by checking if the new name is already in use.
- **Copy:** Create a copy of a file with an automatic numbered suffix (e.g., `file1.txt`) to avoid overwriting original files.
- **Move:** Move a file to another folder within the current directory.
- **Search:** Search for a specific file recursively within the current directory.
- **Organize Files:** Automatically sort files into categorized folders based on their extensions (e.g., Videos, Music, Photos, Python).

## Technologies Used
- Python 3
- `os` module (for file system navigation and operations)
- `shutil` module (for high-level file operations like copying, moving, and safely deleting directories)

## How to Run
1. Make sure Python 3 is installed on your device.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Run the following command:
   ```bash
   python file_manager.py