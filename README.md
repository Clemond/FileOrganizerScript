# File Organizer

A simple Python script to automatically organize files in a folder based on their file types.

## Features

- Sorts files into categories such as:
  - Images (`.jpg`, `.png`, `.gif`, etc.)
  - Documents (`.pdf`, `.docx`, `.txt`, etc.)
  - Videos (`.mp4`, `.mov`, `.avi`, etc.)
  - Music (`.mp3`, `.wav`, etc.)
  - Compressed files (`.zip`, `.rar`, etc.)
- Automatically creates folders if they don't exist.
- Works in the folder where the script is executed.

## Usage

1. Clone the repository
2. Navigate to the folder
```bash
 $cd filorganisator
```
3. Make the script executable (Mac/Linux):
```bash
 $chmod +x organize_files.py
```
4. Add the folder to your PATH (Mac/Linux):
```bash
 $export PATH="/path/to/filorganisator:$PATH"
```
6. Add this line to your ~/.zshrc or ~/.bashrc to make it permanent:
```bash
 $echo 'export PATH="/path/to/filorganisator:$PATH"' >> ~/.zshrc
 $source ~/.zshrc
```
6. Now you can run the script from any folder:
```bash
 $organize_files.py
```
## Requirements

 - Python 3

## License

This project is licensed under the MIT License.
