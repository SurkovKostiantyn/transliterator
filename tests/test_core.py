import unittest
import os
import shutil
import sys
# Add parent dir to path to import core
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from core.transliterator import transliterate_text
from core.file_manager import scan_directory, FileItem, rename_file_item

class TestCore(unittest.TestCase):
    def test_transliterate_ru_ua_mix(self):
        # Ru "File" -> Fyl?? No, Ru "Файл" -> "fayl" usually.
        # "Привет" -> "Pryvet" (UA style: и -> y, е -> e) or "Privet" (RU). 
        # Hybrid logic: и -> y
        self.assertEqual(transliterate_text("Привет Мир"), "Pryvet_Myr")
        self.assertEqual(transliterate_text("Файл.txt"), "Fayl.txt")
        # UA
        self.assertEqual(transliterate_text("Привіт Світ"), "Pryvit_Svit")
        self.assertEqual(transliterate_text("Їжак"), "Yizhak")
        self.assertEqual(transliterate_text("Ґудзик"), "Gudzyk")
        # Ru specific letters in hybrid
        self.assertEqual(transliterate_text("Съезд"), "Sezd") # ъ -> empty
        self.assertEqual(transliterate_text("Эхо"), "Ekho")

    def test_transliterate_symbols(self):
        self.assertEqual(transliterate_text("File (Copy) #1.txt"), "File_Copy_1.txt")
        self.assertEqual(transliterate_text("name with spaces"), "name_with_spaces")

    def test_file_scan_collision(self):
        # Setup temp dir
        test_dir = "test_data"
        if os.path.exists(test_dir):
            shutil.rmtree(test_dir)
        os.makedirs(test_dir)
        
        # Create files
        # Case 1: Simple rename
        with open(os.path.join(test_dir, "Тест.txt"), 'w') as f: f.write("content")
        
        # Case 2: Collision handling (Target exists)
        # We want to rename "Файл.txt" -> "Fayl.txt", but "Fayl.txt" already exists
        with open(os.path.join(test_dir, "Файл.txt"), 'w') as f: f.write("content")
        with open(os.path.join(test_dir, "Fayl.txt"), 'w') as f: f.write("existing content")
        
        # Scan
        items = scan_directory(test_dir)
        
        # Verify
        # "Тест.txt" -> "Test.txt"
        test_item = next(i for i in items if i.original_name == "Тест.txt")
        self.assertEqual(test_item.new_name, "Test.txt")
        
        # "Файл.txt" -> Should NOT be "Fayl.txt" because it exists. Should be "Fayl_1.txt"
        file_item = next(i for i in items if i.original_name == "Файл.txt")
        self.assertNotEqual(file_item.new_name, "Fayl.txt")
        self.assertTrue(file_item.new_name.startswith("Fayl_"))

        # Cleanup
        shutil.rmtree(test_dir)

if __name__ == '__main__':
    unittest.main()
