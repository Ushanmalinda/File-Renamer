# Modern File Renamer for Windows

A beautiful, user-friendly desktop application for batch renaming files on Windows with a modern graphical interface.

## ✨ Features

**🎨 Modern UI Design:**
- Clean, contemporary interface with card-based layout
- **Dark & Light theme toggle** - Switch between themes with one click
- Beautiful color scheme with purple and cyan accents
- Smooth interactions and intuitive design
- Icon-enhanced buttons and labels
- Responsive layout that adapts to window size

**🔄 Multiple Renaming Methods:**

- **Find & Replace** - Replace text in filenames
- **Add Prefix** - Add text at the beginning of filenames
- **Add Suffix** - Add text at the end of filenames
- **Number Sequence** - Rename files with numbered sequence (File_001, File_002, etc.)

**🎯 Additional Options:**

- Case-sensitive search
- Remove spaces from filenames
- Convert to lowercase
- Convert to UPPERCASE

**📁 File Selection:**

- Select individual files
- Select all files from a folder
- Preview changes before applying
- See file locations in organized table view

**🔒 Safe Operations:**

- Preview all changes before renaming
- Confirmation dialog before applying
- Duplicate file detection
- Error handling and reporting
- Color-coded preview table

## Requirements

- Windows 7 or higher
- Python 3.7 or higher
- tkinter (included with Python)

## Installation

1. Make sure Python is installed on your system
2. Download or clone this repository
3. No additional packages required - uses Python standard library!

## Usage

### Running the Application

1. Open PowerShell or Command Prompt
2. Navigate to the folder containing `file_renamer.py`
3. Run:
   ```powershell
   python file_renamer.py
   ```

### How to Use

1. **Select Files:**

   - Click "Select Files" to choose individual files
   - Click "Select Folder" to select all files from a folder
   - You can select multiple times to add more files
     
2. **Choose Renaming Method:**

   - **Find & Replace**: Enter text to find and text to replace with
   - **Add Prefix**: Enter text to add at the start
   - **Add Suffix**: Enter text to add at the end
   - **Number Sequence**: Enter a base name for the numbered files
     
3. **Set Options:**

   - Check "Case Sensitive" for exact match
   - Check "Remove Spaces" to replace spaces with underscores
   - Check "Lowercase All" or "UPPERCASE ALL" for case conversion
     
4. **Preview Changes:**

   - Click "Preview Changes" to see what the new names will be
   - Review the changes in the preview table
     
5. **Apply Rename:**

   - Click "Apply Rename" when satisfied with preview
   - Confirm the operation
   - Files will be renamed!

## Examples

### Example 1: Remove Spaces

- Method: Find & Replace
- Find:  (space)
- Replace with: `_`
- Result: `My File.txt` → `My_File.txt`

### Example 2: Add Prefix

- Method: Add Prefix
- Prefix text: `2025_`
- Result: `report.pdf` → `2025_report.pdf`

### Example 3: Number Sequence

- Method: Number Sequence
- Base name: `Photo`
- Result:
  - `IMG_1234.jpg` → `Photo_001.jpg`
  - `IMG_5678.jpg` → `Photo_002.jpg`

### Example 4: Batch Rename Photos

- Method: Find & Replace
- Find: `IMG_`
- Replace with: `Vacation_`
- Check: Remove Spaces
- Result: `IMG_2024 beach.jpg` → `Vacation_2024_beach.jpg`

## Safety Features

- **Preview First**: Always preview changes before applying
- **Confirmation Dialog**: Requires confirmation before renaming
- **Duplicate Detection**: Warns if target filename already exists
- **Error Handling**: Reports any errors with specific details
- **No Data Loss**: Original files are renamed, not copied or deleted

## Tips

- Always use the **Preview** feature before applying changes
- Start with a small batch of files to test your renaming pattern
- Make sure you have backup of important files
- The application shows the full path of each file in the preview

## Troubleshooting

**Problem**: Application won't start

- **Solution**: Make sure Python is installed and in your PATH

**Problem**: "File already exists" error

- **Solution**: The target filename already exists. Change your renaming pattern or rename/move the existing file first

**Problem**: Changes not showing in preview

- **Solution**: Make sure you've selected files and entered the required text for your chosen method

## 👤 Author

**Ushanmalinda**
- GitHub: [@Ushanmalinda](https://github.com/Ushanmalinda)
- Project Maintainer & Creator

This project is developed and maintained by Ushanmalinda.
