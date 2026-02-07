import unittest
import os
import shutil
import sys
# Add parent dir
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from core.file_manager import FileItem, rename_file_item
# Mocking pdf_converter? or import it.
# We will use the fallback path logic if Word is not available in test env, 
# or ensure pdf converter is resilient.

class TestPDF(unittest.TestCase):
    def test_file_item_pdf_status(self):
        item = FileItem("path/to/doc.docx", "doc.docx", "translit.docx")
        self.assertIsNone(item.pdf_status)
        
    def test_rename_with_pdf_flag_no_file(self):
        # Should fail safely if file doesn't exist
        item = FileItem("dummypath/test.docx", "test.docx", "translit.docx")
        rename_file_item(item, convert_pdf=True)
        self.assertEqual(item.status, "Error") # Rename fails
        
    # We can't really test actual conversion easily without a real docx file 
    # and dependencies installed. But we can test the logic flow.

if __name__ == '__main__':
    unittest.main()
