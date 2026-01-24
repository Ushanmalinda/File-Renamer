"""
File Renaming System - Modern UI Batch File Renamer for Windows
Author: GitHub Copilot
Date: January 2026
"""

import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pathlib import Path
import re
from datetime import datetime


class ModernFileRenamerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Modern File Renamer")
        self.root.geometry("1000x750")
        self.root.resizable(True, True)
        
        # Theme configurations
        self.themes = {
            'dark': {
                'bg': '#1a1a2e',
                'card_bg': '#16213e',
                'primary': '#8b5cf6',
                'primary_hover': '#7c3aed',
                'secondary': '#0ea5e9',
                'success': '#10b981',
                'danger': '#ef4444',
                'warning': '#f59e0b',
                'text': '#e2e8f0',
                'text_light': '#94a3b8',
                'border': '#334155',
                'hover': '#1e293b',
                'row_odd': '#1e293b',
                'row_even': '#16213e',
            },
            'light': {
                'bg': '#f5f6fa',
                'card_bg': '#ffffff',
                'primary': '#5f27cd',
                'primary_hover': '#4a1fa0',
                'secondary': '#00d2d3',
                'success': '#1dd1a1',
                'danger': '#ee5a6f',
                'warning': '#feca57',
                'text': '#2f3640',
                'text_light': '#636e72',
                'border': '#dfe6e9',
                'hover': '#f8f9fa',
                'row_odd': '#f8f9fa',
                'row_even': '#ffffff',
            }
        }
        
        self.current_theme = 'dark'
        self.colors = self.themes[self.current_theme]
        
        self.files_list = []
        self.preview_list = []
        
        self.setup_modern_theme()
        self.setup_ui()
    
    def setup_modern_theme(self):
        """Setup modern theme and styles"""
        self.root.configure(bg=self.colors['bg'])
        
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure main frame
        style.configure('Modern.TFrame', background=self.colors['bg'])
        style.configure('Card.TFrame', background=self.colors['card_bg'], 
                       relief='flat', borderwidth=0)
        
        # Configure labels
        style.configure('Title.TLabel', 
                       background=self.colors['bg'],
                       foreground=self.colors['primary'],
                       font=('Segoe UI', 28, 'bold'))
        
        style.configure('Subtitle.TLabel',
                       background=self.colors['bg'],
                       foreground=self.colors['text_light'],
                       font=('Segoe UI', 11))
        
        style.configure('CardTitle.TLabel',
                       background=self.colors['card_bg'],
                       foreground=self.colors['text'],
                       font=('Segoe UI', 12, 'bold'))
        
        style.configure('Modern.TLabel',
                       background=self.colors['card_bg'],
                       foreground=self.colors['text'],
                       font=('Segoe UI', 10))
        
        style.configure('Count.TLabel',
                       background=self.colors['card_bg'],
                       foreground=self.colors['primary'],
                       font=('Segoe UI', 10, 'bold'))
        
        # Configure buttons
        style.configure('Primary.TButton',
                       background=self.colors['primary'],
                       foreground='white',
                       borderwidth=0,
                       focuscolor='none',
                       font=('Segoe UI', 10, 'bold'),
                       padding=(20, 10))
        
        style.map('Primary.TButton',
                 background=[('active', self.colors['primary_hover'])])
        
        style.configure('Secondary.TButton',
                       background=self.colors['card_bg'],
                       foreground=self.colors['text'],
                       borderwidth=1,
                       relief='solid',
                       font=('Segoe UI', 10),
                       padding=(15, 8))
        
        style.configure('Success.TButton',
                       background=self.colors['success'],
                       foreground='white',
                       borderwidth=0,
                       font=('Segoe UI', 10, 'bold'),
                       padding=(20, 10))
        
        # Configure entries
        style.configure('Modern.TEntry',
                       fieldbackground=self.colors['card_bg'],
                       foreground=self.colors['text'],
                       borderwidth=1,
                       relief='solid',
                       insertcolor=self.colors['text'],
                       padding=10,
                       font=('Segoe UI', 10))
        
        # Configure radiobuttons
        style.configure('Modern.TRadiobutton',
                       background=self.colors['card_bg'],
                       foreground=self.colors['text'],
                       font=('Segoe UI', 10),
                       focuscolor=self.colors['card_bg'])
        
        style.map('Modern.TRadiobutton',
                 background=[('active', self.colors['hover'])],
                 foreground=[('active', self.colors['text'])])
        
        # Configure checkbuttons
        style.configure('Modern.TCheckbutton',
                       background=self.colors['card_bg'],
                       foreground=self.colors['text'],
                       font=('Segoe UI', 10),
                       focuscolor=self.colors['card_bg'])
        
        style.map('Modern.TCheckbutton',
                 background=[('active', self.colors['hover'])],
                 foreground=[('active', self.colors['text'])])
        
        # Configure treeview
        style.configure('Modern.Treeview',
                       background=self.colors['card_bg'],
                       foreground=self.colors['text'],
                       fieldbackground=self.colors['card_bg'],
                       borderwidth=0,
                       font=('Segoe UI', 9))
        
        style.configure('Modern.Treeview.Heading',
                       background=self.colors['primary'],
                       foreground='white',
                       borderwidth=0,
                       font=('Segoe UI', 10, 'bold'))
        
        style.map('Modern.Treeview.Heading',
                 background=[('active', self.colors['primary_hover'])])
        
        style.map('Modern.Treeview',
                 background=[('selected', self.colors['primary'])],
                 foreground=[('selected', 'white')])
        
    def setup_ui(self):
        """Setup the modern user interface"""
        # Main container
        main_frame = ttk.Frame(self.root, padding="20", style='Modern.TFrame')
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Main container
        main_frame = ttk.Frame(self.root, padding="20", style='Modern.TFrame')
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(3, weight=1)
        
        # Header Section
        header_frame = ttk.Frame(main_frame, style='Modern.TFrame')
        header_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 20))
        
        title_label = ttk.Label(header_frame, text="📁 Modern File Renamer", 
                               style='Title.TLabel')
        title_label.pack()
        
        subtitle_label = ttk.Label(header_frame, 
                                   text="Batch rename your files with ease and style", 
                                   style='Subtitle.TLabel')
        subtitle_label.pack(pady=(5, 0))
        
        # Theme toggle button
        theme_toggle_frame = ttk.Frame(header_frame, style='Modern.TFrame')
        theme_toggle_frame.pack(pady=(10, 0))
        
        self.theme_btn = ttk.Button(theme_toggle_frame, 
                                    text="☀️ Light Mode", 
                                    command=self.toggle_theme,
                                    style='Secondary.TButton')
        self.theme_btn.pack()
        
        # File selection card
        file_card = self.create_card(main_frame, "Select Files", row=1, 
                                    column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        
        button_container = ttk.Frame(file_card, style='Card.TFrame')
        button_container.pack(fill=tk.X, pady=5)
        
        btn_frame = ttk.Frame(button_container, style='Card.TFrame')
        btn_frame.pack(side=tk.LEFT)
        
        ttk.Button(btn_frame, text="📂 Select Files", 
                  command=self.select_files,
                  style='Primary.TButton').pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(btn_frame, text="📁 Select Folder", 
                  command=self.select_folder,
                  style='Primary.TButton').pack(side=tk.LEFT, padx=(0, 10))
        
        ttk.Button(btn_frame, text="🗑️ Clear All", 
                  command=self.clear_files,
                  style='Secondary.TButton').pack(side=tk.LEFT)
        
        self.file_count_label = ttk.Label(button_container, 
                                         text="No files selected",
                                         style='Count.TLabel')
        self.file_count_label.pack(side=tk.RIGHT, padx=10)
        
        # Renaming options card
        options_card = self.create_card(main_frame, "Renaming Options", row=2,
                                       column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        
        # Method selection
        method_label = ttk.Label(options_card, text="Rename Method", 
                                style='Modern.TLabel')
        method_label.pack(anchor=tk.W, pady=(5, 8))
        
        self.method_var = tk.StringVar(value="replace")
        method_frame = ttk.Frame(options_card, style='Card.TFrame')
        method_frame.pack(fill=tk.X, pady=(0, 15))
        
        methods = [
            ("🔄 Find & Replace", "replace"),
            ("➕ Add Prefix", "prefix"),
            ("➕ Add Suffix", "suffix"),
            ("🔢 Number Sequence", "sequence")
        ]
        
        for text, value in methods:
            ttk.Radiobutton(method_frame, text=text, 
                          variable=self.method_var, value=value,
                          command=self.update_method_fields,
                          style='Modern.TRadiobutton').pack(side=tk.LEFT, padx=(0, 20))
        
        # Input fields container
        inputs_frame = ttk.Frame(options_card, style='Card.TFrame')
        inputs_frame.pack(fill=tk.X, pady=(0, 15))
        inputs_frame.columnconfigure(0, weight=1)
        
        # Find field
        self.find_label = ttk.Label(inputs_frame, text="Find:", 
                                    style='Modern.TLabel')
        self.find_label.grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        self.find_entry = ttk.Entry(inputs_frame, style='Modern.TEntry')
        self.find_entry.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 15))
        
        # Replace/Text field
        self.replace_label = ttk.Label(inputs_frame, text="Replace with:", 
                                       style='Modern.TLabel')
        self.replace_label.grid(row=2, column=0, sticky=tk.W, pady=(0, 5))
        self.replace_entry = ttk.Entry(inputs_frame, style='Modern.TEntry')
        self.replace_entry.grid(row=3, column=0, sticky=(tk.W, tk.E))
        
        # Additional options
        options_label = ttk.Label(options_card, text="Additional Options", 
                                 style='Modern.TLabel')
        options_label.pack(anchor=tk.W, pady=(15, 8))
        
        options_sub_frame = ttk.Frame(options_card, style='Card.TFrame')
        options_sub_frame.pack(fill=tk.X, pady=(0, 15))
        
        self.case_sensitive_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(options_sub_frame, text="🔤 Case Sensitive", 
                       variable=self.case_sensitive_var,
                       style='Modern.TCheckbutton').pack(side=tk.LEFT, padx=(0, 20))
        
        self.remove_spaces_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(options_sub_frame, text="␣ Remove Spaces", 
                       variable=self.remove_spaces_var,
                       style='Modern.TCheckbutton').pack(side=tk.LEFT, padx=(0, 20))
        
        self.lowercase_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(options_sub_frame, text="abc Lowercase", 
                       variable=self.lowercase_var,
                       style='Modern.TCheckbutton').pack(side=tk.LEFT, padx=(0, 20))
        
        self.uppercase_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(options_sub_frame, text="ABC UPPERCASE", 
                       variable=self.uppercase_var,
                       style='Modern.TCheckbutton').pack(side=tk.LEFT)
        
        # Action buttons
        action_frame = ttk.Frame(options_card, style='Card.TFrame')
        action_frame.pack(pady=(10, 5))
        
        ttk.Button(action_frame, text="👁️ Preview Changes", 
                  command=self.preview_changes,
                  style='Primary.TButton').pack(side=tk.LEFT, padx=(0, 15))
        
        ttk.Button(action_frame, text="✓ Apply Rename", 
                  command=self.apply_rename,
                  style='Success.TButton').pack(side=tk.LEFT)
        
        # Preview card
        preview_card = self.create_card(main_frame, "Preview", row=3,
                                       column=0, sticky=(tk.W, tk.E, tk.N, tk.S), 
                                       pady=(0, 15))
        
        # Create treeview with scrollbars
        tree_container = ttk.Frame(preview_card, style='Card.TFrame')
        tree_container.pack(fill=tk.BOTH, expand=True, pady=5)
        tree_container.columnconfigure(0, weight=1)
        tree_container.rowconfigure(0, weight=1)
        
        tree_scroll_y = ttk.Scrollbar(tree_container)
        tree_scroll_y.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        tree_scroll_x = ttk.Scrollbar(tree_container, orient=tk.HORIZONTAL)
        tree_scroll_x.grid(row=1, column=0, sticky=(tk.W, tk.E))
        
        self.preview_tree = ttk.Treeview(tree_container, 
                                         columns=('Original', 'New', 'Path'),
                                         show='headings',
                                         yscrollcommand=tree_scroll_y.set,
                                         xscrollcommand=tree_scroll_x.set,
                                         style='Modern.Treeview',
                                         height=12)
        
        tree_scroll_y.config(command=self.preview_tree.yview)
        tree_scroll_x.config(command=self.preview_tree.xview)
        
        self.preview_tree.heading('Original', text='Original Name')
        self.preview_tree.heading('New', text='New Name')
        self.preview_tree.heading('Path', text='Location')
        
        self.preview_tree.column('Original', width=300, minwidth=150)
        self.preview_tree.column('New', width=300, minwidth=150)
        self.preview_tree.column('Path', width=350, minwidth=200)
        
        self.preview_tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Alternating row colors
        self.preview_tree.tag_configure('oddrow', background=self.colors['row_odd'])
        self.preview_tree.tag_configure('evenrow', background=self.colors['row_even'])
        
        # Status bar
        status_frame = ttk.Frame(main_frame, style='Card.TFrame', padding="10")
        status_frame.grid(row=4, column=0, sticky=(tk.W, tk.E))
        
        self.status_var = tk.StringVar(value="✨ Ready to rename files")
        status_label = ttk.Label(status_frame, textvariable=self.status_var,
                                style='Modern.TLabel')
        status_label.pack(side=tk.LEFT)
        
        # Store all card frames for theme switching
        self.all_cards = []
    
    def toggle_theme(self):
        """Toggle between dark and light themes"""
        # Switch theme
        self.current_theme = 'light' if self.current_theme == 'dark' else 'dark'
        self.colors = self.themes[self.current_theme]
        
        # Update button text
        if self.current_theme == 'dark':
            self.theme_btn.config(text="☀️ Light Mode")
        else:
            self.theme_btn.config(text="🌙 Dark Mode")
        
        # Reapply theme
        self.setup_modern_theme()
        
        # Update treeview row colors
        self.preview_tree.tag_configure('oddrow', background=self.colors['row_odd'])
        self.preview_tree.tag_configure('evenrow', background=self.colors['row_even'])
        
        # Update all frames
        self.root.configure(bg=self.colors['bg'])
        self.update_widget_colors(self.root)
    
    def update_widget_colors(self, widget):
        """Recursively update widget colors"""
        try:
            widget_class = widget.winfo_class()
            
            # Update Frame widgets
            if widget_class == 'Frame':
                try:
                    bg = widget.cget('bg')
                    if bg in ['#1a1a2e', '#f5f6fa', '#16213e', '#ffffff']:
                        if bg in ['#1a1a2e', '#f5f6fa']:
                            widget.configure(bg=self.colors['bg'])
                        else:
                            widget.configure(bg=self.colors['card_bg'])
                    
                    # Update highlightbackground if present
                    if 'highlightbackground' in widget.keys():
                        widget.configure(highlightbackground=self.colors['border'])
                except:
                    pass
            
            # Recursively update children
            for child in widget.winfo_children():
                self.update_widget_colors(child)
        except:
            pass
    
    def create_card(self, parent, title, row, **grid_kwargs):
        """Create a modern card container"""
        card = tk.Frame(parent, bg=self.colors['card_bg'], 
                       relief='flat', bd=0,
                       highlightbackground=self.colors['border'],
                       highlightthickness=1)
        card.grid(row=row, **grid_kwargs)
        
        # Add subtle shadow effect with padding
        card_inner = tk.Frame(card, bg=self.colors['card_bg'])
        card_inner.pack(fill=tk.BOTH, expand=True, padx=1, pady=1)
        
        title_frame = tk.Frame(card_inner, bg=self.colors['card_bg'])
        title_frame.pack(fill=tk.X, padx=20, pady=(15, 10))
        
        title_label = ttk.Label(title_frame, text=title, style='CardTitle.TLabel')
        title_label.pack(anchor=tk.W)
        
        # Content frame
        content = ttk.Frame(card_inner, style='Card.TFrame')
        content.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 15))
        
        return content
        
    def update_method_fields(self):
        """Update UI fields based on selected method"""
        method = self.method_var.get()
        
        if method == "replace":
            self.find_entry.config(state='normal')
            self.replace_label.config(text="Replace with:")
        elif method == "prefix":
            self.find_entry.config(state='disabled')
            self.replace_label.config(text="Prefix text:")
        elif method == "suffix":
            self.find_entry.config(state='disabled')
            self.replace_label.config(text="Suffix text:")
        elif method == "sequence":
            self.find_entry.config(state='disabled')
            self.replace_label.config(text="Base name:")
            
    def select_files(self):
        """Select individual files"""
        files = filedialog.askopenfilenames(
            title="Select Files to Rename",
            filetypes=[("All Files", "*.*")]
        )
        if files:
            self.files_list.extend(files)
            self.files_list = list(set(self.files_list))  # Remove duplicates
            self.update_file_count()
            self.status_var.set(f"✓ Added {len(files)} file(s)")
            
    def select_folder(self):
        """Select all files in a folder"""
        folder = filedialog.askdirectory(title="Select Folder")
        if folder:
            files = [os.path.join(folder, f) for f in os.listdir(folder) 
                    if os.path.isfile(os.path.join(folder, f))]
            self.files_list.extend(files)
            self.files_list = list(set(self.files_list))  # Remove duplicates
            self.update_file_count()
            self.status_var.set(f"✓ Added {len(files)} file(s) from folder")
            
    def clear_files(self):
        """Clear all selected files"""
        self.files_list = []
        self.preview_list = []
        self.preview_tree.delete(*self.preview_tree.get_children())
        self.update_file_count()
        self.status_var.set("🗑️ Cleared all files")
        
    def update_file_count(self):
        """Update the file count label"""
        count = len(self.files_list)
        self.file_count_label.config(
            text=f"{count} file(s) selected" if count > 0 else "No files selected"
        )
        
    def generate_new_name(self, filepath, index):
        """Generate new filename based on selected method"""
        directory = os.path.dirname(filepath)
        filename = os.path.basename(filepath)
        name, ext = os.path.splitext(filename)
        
        method = self.method_var.get()
        new_name = name
        
        if method == "replace":
            find_text = self.find_entry.get()
            replace_text = self.replace_entry.get()
            
            if find_text:
                if self.case_sensitive_var.get():
                    new_name = new_name.replace(find_text, replace_text)
                else:
                    pattern = re.compile(re.escape(find_text), re.IGNORECASE)
                    new_name = pattern.sub(replace_text, new_name)
                    
        elif method == "prefix":
            prefix = self.replace_entry.get()
            new_name = prefix + new_name
            
        elif method == "suffix":
            suffix = self.replace_entry.get()
            new_name = new_name + suffix
            
        elif method == "sequence":
            base_name = self.replace_entry.get() or "File"
            new_name = f"{base_name}_{index + 1:03d}"
            
        # Apply additional options
        if self.remove_spaces_var.get():
            new_name = new_name.replace(" ", "_")
            
        if self.lowercase_var.get():
            new_name = new_name.lower()
            
        if self.uppercase_var.get():
            new_name = new_name.upper()
            
        return os.path.join(directory, new_name + ext)
        
    def preview_changes(self):
        """Preview the rename changes"""
        if not self.files_list:
            messagebox.showwarning("No Files", "Please select files first!")
            return
            
        # Clear previous preview
        self.preview_tree.delete(*self.preview_tree.get_children())
        self.preview_list = []
        
        # Generate preview
        for idx, filepath in enumerate(sorted(self.files_list)):
            if os.path.exists(filepath):
                new_path = self.generate_new_name(filepath, idx)
                original_name = os.path.basename(filepath)
                new_name = os.path.basename(new_path)
                directory = os.path.dirname(filepath)
                
                # Add to tree with alternating colors
                tag = 'evenrow' if idx % 2 == 0 else 'oddrow'
                self.preview_tree.insert('', tk.END, 
                                        values=(original_name, new_name, directory),
                                        tags=(tag,))
                
                self.preview_list.append((filepath, new_path))
                
        self.status_var.set(f"👁️ Preview generated for {len(self.preview_list)} file(s)")
        
    def apply_rename(self):
        """Apply the rename operation"""
        if not self.preview_list:
            messagebox.showwarning("No Preview", 
                                  "Please preview changes first!")
            return
            
        # Confirm action
        result = messagebox.askyesno("Confirm Rename", 
                                     f"Are you sure you want to rename {len(self.preview_list)} file(s)?")
        if not result:
            return
            
        success_count = 0
        error_count = 0
        errors = []
        
        for old_path, new_path in self.preview_list:
            try:
                if os.path.exists(old_path):
                    # Check if target already exists
                    if os.path.exists(new_path) and old_path != new_path:
                        errors.append(f"{os.path.basename(new_path)} - File already exists")
                        error_count += 1
                    else:
                        os.rename(old_path, new_path)
                        success_count += 1
            except Exception as e:
                errors.append(f"{os.path.basename(old_path)} - {str(e)}")
                error_count += 1
                
        # Show results
        message = f"Successfully renamed {success_count} file(s)"
        if error_count > 0:
            message += f"\n{error_count} error(s) occurred:\n" + "\n".join(errors[:5])
            if len(errors) > 5:
                message += f"\n... and {len(errors) - 5} more errors"
            messagebox.showwarning("Rename Complete", message)
        else:
            messagebox.showinfo("✓ Success", message)
            
        # Clear and refresh
        self.clear_files()
        self.status_var.set(f"✓ Renamed {success_count} file(s)")


def main():
    """Main entry point"""
    root = tk.Tk()
    app = ModernFileRenamerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
