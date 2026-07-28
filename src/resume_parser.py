import customtkinter as ctk
from tkinter import filedialog, messagebox
import pdfplumber
import os


class ResumeParser:

    def __init__(self, window):

        self.window = window

        self.window.title("HireSense - Resume Parser")
        self.window.state("zoomed")
        self.window.configure(fg_color="#EEF3F9")

        self.create_widgets()

    def create_widgets(self):

        header = ctk.CTkFrame(
            self.window,
            height=70,
            fg_color="white",
            corner_radius=15
        )

        header.pack(fill="x", padx=20, pady=20)

        ctk.CTkLabel(
            header,
            text="Resume Parser",
            font=("Segoe UI", 28, "bold"),
            text_color="#17375E"
        ).pack(side="left", padx=20)

        body = ctk.CTkFrame(
            self.window,
            fg_color="white",
            corner_radius=15
        )

        body.pack(fill="both", expand=True, padx=20, pady=20)

        ctk.CTkButton(
            body,
            text="Upload Resume (PDF)",
            width=250,
            height=45,
            command=self.open_resume
        ).pack(pady=20)

        self.output = ctk.CTkTextbox(
            body,
            width=900,
            height=500
        )

        self.output.pack(padx=20, pady=20)

    def open_resume(self):

        file = filedialog.askopenfilename(

            filetypes=[
                ("PDF Files", "*.pdf")
            ]
        )

        if not file:
            return

        self.parse_resume(file)

    def parse_resume(self, filepath):

        try:

            text = ""

            with pdfplumber.open(filepath) as pdf:

                for page in pdf.pages:
                    page_text = page.extract_text()

                    if page_text:
                        text += page_text + "\n"

            skills = []

            keywords = [
                "Python",
                "Java",
                "SQL",
                "MySQL",
                "HTML",
                "CSS",
                "JavaScript",
                "Flask",
                "Django",
                "Excel",
                "Machine Learning",
                "Pandas",
                "NumPy",
                "Tableau"
            ]

            for skill in keywords:

                if skill.lower() in text.lower():
                    skills.append(skill)

            self.output.delete("1.0", "end")

            self.output.insert(
                "end",
                f"Resume File:\n{os.path.basename(filepath)}\n\n"
            )

            self.output.insert(
                "end",
                "Detected Skills:\n\n"
            )

            if skills:

                self.output.insert("end", f"Total Skills Found : {len(skills)}\n\n")

                for s in skills:
                    self.output.insert("end", f"✔ {s}\n")

            else:

                self.output.insert("end", "No predefined skills detected.")

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )


if __name__ == "__main__":

    root = ctk.CTk()

    ResumeParser(root)

    root.mainloop()