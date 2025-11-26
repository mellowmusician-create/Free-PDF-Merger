#simple pdf merger because other stand alone merger services are expensive!
#enjoy!


import customtkinter as ctk
from tkinter import filedialog, messagebox
from pypdf import PdfReader, PdfWriter

MAX_FILES = 10
DARK_GRAY = "#2e2e2e"

class PDFMergerApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("PDF Merger")
        self.geometry("720x450")  
    
        try:
            from tkinter import PhotoImage
            icon = PhotoImage(file="app_icon.png")
            self.iconphoto(False, icon)
        except Exception as e:
            print("Could not load icon:", e)

        self.pdf_list = []

        self.list_frame = ctk.CTkFrame(self, fg_color="#1e1e1e")
        self.list_frame.pack(fill="both", expand=True, padx=15, pady=15)

        self.listbox = ctk.CTkScrollableFrame(self.list_frame, fg_color="#1e1e1e")
        self.listbox.pack(fill="both", expand=True)

        self.labels = []
        self.selected_index = None

       
        btn_frame = ctk.CTkFrame(self, fg_color=DARK_GRAY)
        btn_frame.pack(fill="x", padx=15, pady=(0,15))

        
        self.add_btn = ctk.CTkButton(btn_frame, text="Add PDF", command=self.add_pdf, corner_radius=10)
        self.add_btn.pack(side="left", padx=5, expand=True)

        
        self.remove_btn = ctk.CTkButton(btn_frame, text="Remove Selected", command=self.remove_selected, corner_radius=10)
        self.remove_btn.pack(side="left", padx=5, expand=True)

        
        self.up_btn = ctk.CTkButton(btn_frame, text="Move Up", command=self.move_up, corner_radius=10)
        self.up_btn.pack(side="left", padx=5, expand=True)

      
        self.down_btn = ctk.CTkButton(btn_frame, text="Move Down", command=self.move_down, corner_radius=10)
        self.down_btn.pack(side="left", padx=5, expand=True)

                self.reset_btn = ctk.CTkButton(btn_frame, text="Reset List", command=self.reset_list,
                                       fg_color="#aa0000", hover_color="#dd0000", corner_radius=10)
        self.reset_btn.pack(side="left", padx=5, expand=True)
        
        
        self.merge_btn = ctk.CTkButton(self, text="Merge PDFs", command=self.merge_pdfs,
                                       fg_color="#008800", hover_color="#00bb00",
                                       corner_radius=12, height=40,
                                       font=ctk.CTkFont(size=14, weight="bold"))
        self.merge_btn.pack(fill="x", padx=15, pady=(0,15))

    def refresh_listbox(self):
        for lbl in self.labels:
            lbl.destroy()
        self.labels.clear()

        for i, pdf in enumerate(self.pdf_list):
            lbl = ctk.CTkLabel(self.listbox, text=pdf, anchor="w", fg_color="#333333",
                               corner_radius=5, padx=10, pady=6)
            lbl.pack(fill="x", pady=2)
            self.labels.append(lbl)

        self.selected_index = None

        for idx, lbl in enumerate(self.labels):
            lbl.bind("<Button-1>", lambda e, i=idx: self.select_label(i))

    def select_label(self, index):
        for lbl in self.labels:
            lbl.configure(fg_color="#333333")
        self.labels[index].configure(fg_color="#005500")
        self.selected_index = index

    def add_pdf(self):
        if len(self.pdf_list) >= MAX_FILES:
            messagebox.showwarning("Limit reached", f"Cannot add more than {MAX_FILES} PDFs.")
            return
        files = filedialog.askopenfilenames(title="Select PDF files", filetypes=[("PDF files", "*.pdf")])
        for file in files:
            if len(self.pdf_list) >= MAX_FILES:
                messagebox.showwarning("Limit reached", f"Cannot add more than {MAX_FILES} PDFs.")
                break
            if file not in self.pdf_list:
                self.pdf_list.append(file)
        self.refresh_listbox()

    def remove_selected(self):
        if self.selected_index is None:
            messagebox.showwarning("No Selection", "Select a PDF by clicking on it first.")
            return
        del self.pdf_list[self.selected_index]
        self.selected_index = None
        self.refresh_listbox()

    def move_up(self):
        if self.selected_index is None:
            messagebox.showwarning("No Selection", "Select a PDF by clicking on it first.")
            return
        idx = self.selected_index
        if idx == 0:
            return
        self.pdf_list[idx-1], self.pdf_list[idx] = self.pdf_list[idx], self.pdf_list[idx-1]
        self.selected_index = idx-1
        self.refresh_listbox()
        self.select_label(self.selected_index)

    def move_down(self):
        if self.selected_index is None:
            messagebox.showwarning("No Selection", "Select a PDF by clicking on it first.")
            return
        idx = self.selected_index
        if idx == len(self.pdf_list) - 1:
            return
        self.pdf_list[idx+1], self.pdf_list[idx] = self.pdf_list[idx], self.pdf_list[idx+1]
        self.selected_index = idx+1
        self.refresh_listbox()
        self.select_label(self.selected_index)

    def reset_list(self):
        if messagebox.askyesno("Confirm Reset", "Are you sure you want to clear the entire PDF list?"):
            self.pdf_list.clear()
            self.selected_index = None
            self.refresh_listbox()

    def merge_pdfs(self):
        if not self.pdf_list:
            messagebox.showerror("No PDFs", "Add some PDFs first!")
            return
        output_path = filedialog.asksaveasfilename(defaultextension=".pdf",
                                                   filetypes=[("PDF files", "*.pdf")],
                                                   title="Save Merged PDF As")
        if not output_path:
            return

        writer = PdfWriter()
        try:
            for pdf_file in self.pdf_list:
                reader = PdfReader(pdf_file)
                for page in reader.pages:
                    writer.add_page(page)
            with open(output_path, "wb") as f_out:
                writer.write(f_out)
            messagebox.showinfo("Success", f"Merged PDF saved to:\n{output_path}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to merge PDFs:\n{e}")

if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("dark-blue")
    app = PDFMergerApp()
    app.mainloop()
