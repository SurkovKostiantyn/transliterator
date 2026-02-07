import customtkinter as ctk
from tkinter import filedialog, messagebox
import os
from typing import List
from core.file_manager import scan_directory, rename_file_item, FileItem
from ui.locales import LOCALES

class TransliteratorApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.lang = "ua" # Default language
        self.t = LOCALES[self.lang]

        self.title(self.t["title"])
        self.geometry("900x600") # Slightly wider for lang button
        
        # Theme setup
        ctk.set_appearance_mode("System")
        ctk.set_default_color_theme("blue")

        # Data
        self.current_directory = ""
        self.file_items: List[FileItem] = []

        # UI Layout
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        # 1. Top Bar
        self.top_frame = ctk.CTkFrame(self, corner_radius=0)
        self.top_frame.grid(row=0, column=0, sticky="ew", padx=10, pady=10)
        self.top_frame.grid_columnconfigure(1, weight=1)

        self.lbl_path = ctk.CTkLabel(self.top_frame, text=self.t["directory"])
        self.lbl_path.grid(row=0, column=0, padx=(10, 5), pady=10)

        self.entry_path = ctk.CTkEntry(self.top_frame, placeholder_text=self.t["placeholder"])
        self.entry_path.grid(row=0, column=1, sticky="ew", padx=5, pady=10)
        self.entry_path.configure(state="readonly")

        self.btn_browse = ctk.CTkButton(self.top_frame, text=self.t["browse"], command=self.browse_directory, width=100)
        self.btn_browse.grid(row=0, column=2, padx=(5, 10), pady=10)

        self.chk_pdf = ctk.CTkSwitch(self.top_frame, text=self.t["docx_to_pdf"])
        self.chk_pdf.grid(row=0, column=3, padx=(10, 5))
        
        self.chk_show_all = ctk.CTkCheckBox(self.top_frame, text=self.t["show_all"], command=self.apply_filter)
        self.chk_show_all.grid(row=0, column=4, padx=(5, 10))
        
        self.btn_lang = ctk.CTkButton(self.top_frame, text="UA / EN", command=self.toggle_language, width=60, fg_color="gray")
        self.btn_lang.grid(row=0, column=5, padx=(5, 10))

        # 2. Middle: File List Preview
        # Header
        self.header_frame = ctk.CTkFrame(self, height=30, fg_color="transparent")
        self.header_frame.grid(row=1, column=0, sticky="new", padx=10, pady=(0, 0))
        self.header_frame.grid_columnconfigure(0, weight=0)
        self.header_frame.grid_columnconfigure(1, weight=1) 
        self.header_frame.grid_columnconfigure(2, weight=1) 
        self.header_frame.grid_columnconfigure(3, weight=0)

        self.chk_select_all = ctk.CTkCheckBox(self.header_frame, text="", width=24, command=self.on_select_all)
        self.chk_select_all.grid(row=0, column=0, padx=(5,0), pady=5)

        self.lbl_header_orig = ctk.CTkLabel(self.header_frame, text=self.t["header_orig"], anchor="w", font=("Arial", 12, "bold"))
        self.lbl_header_orig.grid(row=0, column=1, sticky="ew", padx=5)
        
        self.lbl_header_new = ctk.CTkLabel(self.header_frame, text=self.t["header_new"], anchor="w", font=("Arial", 12, "bold"))
        self.lbl_header_new.grid(row=0, column=2, sticky="ew", padx=5)
        
        self.lbl_header_status = ctk.CTkLabel(self.header_frame, text=self.t["header_status"], anchor="w", font=("Arial", 12, "bold"))
        self.lbl_header_status.grid(row=0, column=3, sticky="ew", padx=5, ipadx=20)

        # Scrollable Content
        self.scroll_frame = ctk.CTkScrollableFrame(self, label_text=self.t["files_preview"])
        self.scroll_frame.grid(row=2, column=0, sticky="nsew", padx=10, pady=(0, 10))
        self.scroll_frame.grid_columnconfigure(0, weight=0) 
        self.scroll_frame.grid_columnconfigure(1, weight=1)
        self.scroll_frame.grid_columnconfigure(2, weight=1)
        self.scroll_frame.grid_columnconfigure(3, weight=0)
        
        self.item_vars = []
        self.all_file_items = []

        # 3. Bottom: Actions
        self.bottom_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.bottom_frame.grid(row=3, column=0, sticky="ew", padx=10, pady=10)
        self.bottom_frame.grid_columnconfigure(0, weight=0) 
        self.bottom_frame.grid_columnconfigure(1, weight=1) 
        self.bottom_frame.grid_columnconfigure(2, weight=0)

        self.lbl_stats = ctk.CTkLabel(self.bottom_frame, text=f"0 {self.t['files_found']}", text_color="gray")
        self.lbl_stats.grid(row=0, column=0, sticky="w", padx=10)
        
        self.progressbar = ctk.CTkProgressBar(self.bottom_frame, height=10)
        self.progressbar.set(0)

        self.btn_clear = ctk.CTkButton(self.bottom_frame, text=self.t["clear"], command=self.clear_selection, fg_color="gray", hover_color="darkgray")
        self.btn_clear.grid(row=0, column=2, padx=5)

        self.btn_rename = ctk.CTkButton(self.bottom_frame, text=self.t["start"], command=self.rename_all, fg_color="green", hover_color="darkgreen")
        self.btn_rename.grid(row=0, column=3, padx=5)
        
        self.bottom_frame.grid_columnconfigure(2, weight=0)
        self.bottom_frame.grid_columnconfigure(3, weight=0)
        
        self.btn_rename.configure(state="disabled")
        self.btn_clear.configure(state="disabled")

    def toggle_language(self):
        self.lang = "en" if self.lang == "ua" else "ua"
        self.t = LOCALES[self.lang]
        self.update_ui_text()
        
    def update_ui_text(self):
        self.title(self.t["title"])
        self.lbl_path.configure(text=self.t["directory"])
        self.entry_path.configure(placeholder_text=self.t["placeholder"])
        self.btn_browse.configure(text=self.t["browse"])
        self.chk_pdf.configure(text=self.t["docx_to_pdf"])
        self.chk_show_all.configure(text=self.t["show_all"])
        
        self.lbl_header_orig.configure(text=self.t["header_orig"])
        self.lbl_header_new.configure(text=self.t["header_new"])
        self.lbl_header_status.configure(text=self.t["header_status"])
        self.scroll_frame.configure(label_text=self.t["files_preview"])
        
        self.btn_clear.configure(text=self.t["clear"])
        self.btn_rename.configure(text=self.t["start"])
        
        self.lbl_stats.configure(text=f"{len(self.file_items)} {self.t['files_found']}")
        
        # We also need to update status text in the file list if it's visible
        self.update_file_list()

    def browse_directory(self):
        path = filedialog.askdirectory()
        if path:
            self.load_directory(path)

    def load_directory(self, path):
        self.current_directory = path
        self.entry_path.configure(state="normal")
        self.entry_path.delete(0, "end")
        self.entry_path.insert(0, path)
        self.entry_path.configure(state="readonly")

        self.all_file_items = scan_directory(path)
        self.apply_filter()
        
    def apply_filter(self):
        show_all = bool(self.chk_show_all.get())
        
        if show_all:
            self.file_items = self.all_file_items
        else:
            extensions = ['.doc', '.docx', '.rtf', '.odt']
            self.file_items = [
                item for item in self.all_file_items 
                if any(item.original_name.lower().endswith(ext) for ext in extensions)
            ]
            
        self.update_file_list()
        
        self.lbl_stats.configure(text=f"{len(self.file_items)} {self.t['files_found']}")
        self.progressbar.grid_forget() 
        self.progressbar.set(0) 
        
        if self.file_items:
            self.btn_rename.configure(state="normal")
            self.btn_clear.configure(state="normal")
        else:
            self.btn_rename.configure(state="disabled")
            self.btn_clear.configure(state="disabled")
            
    def on_select_all(self):
        new_state = self.chk_select_all.get()
        for var in self.item_vars:
            var.set(new_state)

    def update_file_list(self):
        for widget in self.scroll_frame.winfo_children():
            widget.destroy()
            
        self.item_vars = []
        is_dark = ctk.get_appearance_mode()=="Dark"
            
        for idx, item in enumerate(self.file_items):
            var = ctk.IntVar(value=0) # Default Unselected
            chk = ctk.CTkCheckBox(self.scroll_frame, text="", variable=var, width=24)
            chk.grid(row=idx, column=0, padx=(5,0), pady=2)
            self.item_vars.append(var)
            
            lbl_orig = ctk.CTkLabel(self.scroll_frame, text=item.original_name, anchor="w")
            lbl_orig.grid(row=idx, column=1, sticky="ew", padx=5, pady=2)
            
            lbl_new = ctk.CTkLabel(self.scroll_frame, text=item.new_name, anchor="w", text_color="cyan" if item.original_name != item.new_name else "gray")
            lbl_new.grid(row=idx, column=2, sticky="ew", padx=5, pady=2)
            
            # Localize status
            status_map = {
                "Pending": "status_pending",
                "Done": "status_done",
                "Copied": "status_copied",
                "Skipped": "status_skipped",
                "Error": "status_error",
                "PDF Only": "status_pdf_only"
            }
            
            raw_status = item.status
            loc_status = self.t.get(status_map.get(raw_status, ""), raw_status)
            
            status_text = loc_status
            if item.pdf_status:
                pdf_st_map = {
                    "Created": "pdf_created",
                    "Failed": "pdf_failed",
                    "Failed (Source missing)": "pdf_source_missing"
                }
                pdf_loc_status = self.t.get(pdf_st_map.get(item.pdf_status, ""), item.pdf_status)
                status_text += f" (PDF: {pdf_loc_status})"
                
            status_color = "black"
            if is_dark: status_color = "white"

            if item.status == "Done" or item.status == "Copied" or item.status == "PDF Only": status_color = "green"
            elif item.status == "Error": status_color = "red"
            elif item.status == "Skipped": status_color = "gray"
            
            lbl_status = ctk.CTkLabel(self.scroll_frame, text=status_text, anchor="w", text_color=status_color)
            lbl_status.grid(row=idx, column=3, sticky="ew", padx=5, pady=2)

    def clear_selection(self):
        self.current_directory = ""
        self.file_items = []
        self.all_file_items = []
        self.item_vars = []
        self.entry_path.configure(state="normal")
        self.entry_path.delete(0, "end")
        self.entry_path.configure(state="readonly")
        self.progressbar.grid_forget()
        self.progressbar.set(0)
        
        for widget in self.scroll_frame.winfo_children():
            widget.destroy()
            
        self.lbl_stats.configure(text=f"0 {self.t['files_found']}")
        self.btn_rename.configure(state="disabled")
        self.btn_clear.configure(state="disabled")

    def rename_all(self):
        convert_pdf = bool(self.chk_pdf.get())
        
        items_to_process = []
        for idx, item in enumerate(self.file_items):
             if idx < len(self.item_vars) and self.item_vars[idx].get() == 1:
                 if item.status == "Pending":
                     items_to_process.append(item)
        
        total = len(items_to_process)
        if total == 0:
            messagebox.showinfo(self.t["msg_success"], self.t["msg_no_files"])
            return

        count = 0
        errors = 0
        
        self.btn_rename.configure(state="disabled")
        self.progressbar.grid(row=0, column=1, sticky="ew", padx=20)
        self.progressbar.set(0)
        
        for idx, item in enumerate(items_to_process):
            success = rename_file_item(item, convert_pdf=convert_pdf)
            if success:
                count += 1
            else:
                errors += 1
            
            progress = (idx + 1) / total
            self.progressbar.set(progress)
            self.update_file_list() 
            self.update() 
            
        self.update_file_list() 
        self.btn_rename.configure(state="normal")
        self.progressbar.grid_forget() 
        
        msg = self.t["msg_finished"].format(count=count, errors=errors)
        if errors > 0:
            messagebox.showwarning(self.t["msg_success"], msg)
        else:
            messagebox.showinfo(self.t["msg_success"], msg)
            
        if self.current_directory:
             self.load_directory(self.current_directory)
