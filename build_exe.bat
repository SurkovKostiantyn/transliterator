@echo off
echo Building File Transliterator...

:: Get CustomTkinter Path
for /f "tokens=*" %%i in ('python -c "import customtkinter; print(customtkinter.__path__[0])"') do set CTK_PATH=%%i

echo CustomTkinter Path: %CTK_PATH%

:: Run PyInstaller
:: --noconfirm: overwrites output directory
:: --onedir: creates a single folder (easier for debugging missing files than onefile)
:: --windowed: no console window
:: --add-data: include customtkinter theme/json files
:: --name: executable name
:: --icon: (optional, skipping for now)

python -m PyInstaller --noconfirm --onefile --windowed ^
    --add-data "%CTK_PATH%;customtkinter/" ^
    --hidden-import "docx2pdf" ^
    --hidden-import "reportlab" ^
    --hidden-import "PIL" ^
    --hidden-import "PIL._tkinter_finder" ^
    --name "FileTransliterator_MVP" ^
    main.py

echo Build Complete. Check dist/FileTransliterator_MVP folder.
