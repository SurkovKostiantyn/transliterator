import os
import shutil
from typing import List, Optional
from dataclasses import dataclass
from core.transliterator import transliterate_text
from core.pdf_converter import convert_to_pdf

@dataclass
class FileItem:
    original_path: str
    original_name: str
    new_name: str
    status: str = "Pending" # Pending, Done, Error, Collision
    error_message: Optional[str] = None
    pdf_status: Optional[str] = None # None, Created, Failed, Skipped

    @property
    def new_path(self):
        return os.path.join(os.path.dirname(self.original_path), self.new_name)

def scan_directory(directory_path: str) -> List[FileItem]:
    """
    Scans the directory and proposes new names for files.
    """
    if not os.path.exists(directory_path):
        return []

    file_items = []
    
    # Filter only files, ignore directories for now as per MVP
    files = [f for f in os.listdir(directory_path) if os.path.isfile(os.path.join(directory_path, f))]
    
    for filename in files:
        name_root, extension = os.path.splitext(filename)
        
        # Transliterate the name part only
        new_name_root = transliterate_text(name_root)
        new_filename = f"{new_name_root}{extension}"
        
        # Initial check, logic will be handled better below
        item = FileItem(
            original_path=os.path.join(directory_path, filename),
            original_name=filename,
            new_name=new_filename
        )
        file_items.append(item)

    # Collision Resolution
    final_items = []
    processed_names = set()
    
    for item in file_items:
        base_new_name = item.new_name
        name_root, extension = os.path.splitext(base_new_name)
        
        counter = 1
        candidate_name = base_new_name
        
        # Check collision with OTHER proposed names (processed_names) OR existing files
        while candidate_name in processed_names or (os.path.exists(os.path.join(directory_path, candidate_name)) and candidate_name != item.original_name):
            candidate_name = f"{name_root}_{counter}{extension}"
            counter += 1
            
        item.new_name = candidate_name
        processed_names.add(candidate_name)
        final_items.append(item)
        
    return final_items

def rename_file_item(item: FileItem, convert_pdf: bool = False) -> bool:
    """
    Process a single file item. 
    - Always preserves original file (Copy mode).
    - If convert_pdf=True and file is .docx: Creates PDF only (TransliteratedName.pdf).
    - Otherwise: Creates transliterated copy of the file (TransliteratedName.ext).
    """
    process_success = False
    
    # Check if target is .docx and we are converting
    name_root, ext = os.path.splitext(item.new_name)
    is_docx_conversion = convert_pdf and ext.lower() == '.docx'
    
    # Define Target Path
    if is_docx_conversion:
        # Target is PDF
        target_name = f"{name_root}.pdf"
        target_path = os.path.join(os.path.dirname(item.new_path), target_name)
    else:
        # Target is Normal File
        target_name = item.new_name
        target_path = item.new_path
        
    try:
        # Check if destination exists
        if os.path.exists(target_path):
             item.status = "Error"
             item.error_message = f"Dest exists"
             return False

        if is_docx_conversion:
            # Convert directly from Original -> Target PDF
            if convert_to_pdf(item.original_path, target_path):
                item.pdf_status = "Created"
                item.status = "PDF Only"
                process_success = True
            else:
                item.status = "Error"
                item.error_message = "PDF Fail"
                item.pdf_status = "Failed"
                process_success = False
        else:
            # Standard Copy
            # If name is same (and path is same), we might be overwriting or doing nothing.
            if item.original_name == item.new_name and os.path.dirname(item.original_path) == os.path.dirname(target_path):
                 item.status = "Skipped"
                 process_success = True
            else:
                shutil.copy2(item.original_path, target_path)
                item.status = "Copied"
                process_success = True
                
    except Exception as e:
        item.status = "Error"
        item.error_message = str(e)
        process_success = False
        
    return process_success
