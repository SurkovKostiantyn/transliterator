# File Transliterator MVP

🇺 in [Ukrainian](#ukrainian-version) below.

A simple yet powerful tool for bulk transliteration of filenames (Cyrillic to Latin) and optional conversion of DOCX files to PDF. Built with Python and CustomTkinter.

## Features

*   **Bulk Renaming:** Scans a directory and suggests transliterated names (e.g., `Документ.docx` -> `Dokument.docx`).
*   **Hybrid Transliteration:** Optimized for Ukrainian phonetics (e.g., `Г` -> `H`, `И` -> `Y`).
*   **Safe Operation:** **Always creates copies** of your files. The original files are never modified or deleted.
*   **DOCX to PDF:** Optionally convert Word documents to PDF during the process.
*   **Smart Filtering:** Automatically filters for document formats (`.doc`, `.docx`, `.rtf`, `.odt`), with a "Show All" option.
*   **Modern UI:** Clean, dark-mode friendly interface using CustomTkinter.
*   **Multi-language:** Support for English and Ukrainian interfaces.

## Installation & Usage

### Option 1: Standalone EXE (Windows)
If you have the `dist/FileTransliterator_MVP.exe` file:
1.  Just run the executable.
2.  No Python installation required.

### Option 2: Run from Source
1.  **Install Python 3.10+**.
2.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Run the App:**
    ```bash
    python main.py
    ```

## How to Build (EXE)

To compile the application into a single executable:
1.  Ensure you have the dependencies installed.
2.  Run the build script:
    ```bash
    build_exe.bat
    ```
3.  The executable will be in `dist/`.

---

<a name="ukrainian-version"></a>
# Файловий Транслітератор MVP

Простий та потужний інструмент для масової транслітерації назв файлів (з кирилиці на латиницю) та додаткової конвертації DOCX файлів у PDF. Створено на Python з використанням CustomTkinter.

## Можливості

*   **Масове перейменування:** Сканує папку та пропонує транслітеровані назви (наприклад, `Документ.docx` -> `Dokument.docx`).
*   **Гібридна транслітерація:** Оптимізовано для української фонетики (наприклад, `Г` -> `H`, `И` -> `Y`).
*   **Безпечна робота:** Програма **завжди створює копії**. Оригінальні файли ніколи не змінюються та не видаляються.
*   **DOCX в PDF:** Опціональна конвертація Word документів у PDF під час обробки.
*   **Розумний фільтр:** Автоматично показує лише документи (`.doc`, `.docx`, `.rtf`, `.odt`), є опція "Показати всі файли".
*   **Сучасний інтерфейс:** Зручний темний дизайн (CustomTkinter).
*   **Багатомовність:** Підтримка української та англійської мов інтерфейсу.

## Встановлення та використання

### Варіант 1: EXE файл (Windows)
Якщо у вас є файл `dist/FileTransliterator_MVP.exe`:
1.  Просто запустіть його.
2.  Встановлення Python не потрібне.

### Варіант 2: Запуск з вихідного коду
1.  **Встановіть Python 3.10+**.
2.  **Встановіть залежності:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Запустіть програму:**
    ```bash
    python main.py
    ```

## Як зібрати (EXE)

Щоб скомпілювати програму в один виконуваний файл:
1.  Переконайтеся, що всі залежності встановлені.
2.  Запустіть скрипт збірки:
    ```bash
    build_exe.bat
    ```
3.  Готовий файл з'явиться у папці `dist/`.
