import customtkinter as ctk
from tkinter import ttk, messagebox, filedialog
from database import Database
from theme import *


class Candidate:

    def __init__(self, window):

        self.window = window

        self.db = Database()

        self.window.title("HireSense - Candidate Management")

        self.window.state("zoomed")

        self.window.configure(fg_color="#EEF3F9")

        self.create_widgets()

        self.load_candidates()

    def create_widgets(self):

    # ================= HEADER =================

        header = ctk.CTkFrame(
            self.window,
            height=70,
            fg_color="white",
            corner_radius=15
        )

        header.pack(fill="x", padx=20, pady=20)

        title = ctk.CTkLabel(
            header,
            text="Candidate Management",
            font=("Segoe UI", 28, "bold"),
            text_color="#17375E"
        )

        title.pack(side="left", padx=20)

        # ================= FORM =================

        form = ctk.CTkFrame(
            self.window,
            fg_color="white",
            corner_radius=15
        )

        form.pack(fill="x", padx=20)

        # -------- Row 1 --------

        ctk.CTkLabel(form, text="Name").grid(row=0, column=0, padx=15, pady=10, sticky="w")
        self.name = ctk.CTkEntry(form, width=250)
        self.name.grid(row=0, column=1)

        ctk.CTkLabel(form, text="Email").grid(row=0, column=2, padx=15)
        self.email = ctk.CTkEntry(form, width=250)
        self.email.grid(row=0, column=3)

        # -------- Row 2 --------

        ctk.CTkLabel(form, text="Phone").grid(row=1, column=0, padx=15, pady=10, sticky="w")
        self.phone = ctk.CTkEntry(form, width=250)
        self.phone.grid(row=1, column=1)

        ctk.CTkLabel(form, text="Education").grid(row=1, column=2, padx=15)
        self.education = ctk.CTkEntry(form, width=250)
        self.education.grid(row=1, column=3)

        # -------- Row 3 --------

        ctk.CTkLabel(form, text="College").grid(row=2, column=0, padx=15, pady=10, sticky="w")
        self.college = ctk.CTkEntry(form, width=250)
        self.college.grid(row=2, column=1)

        ctk.CTkLabel(form, text="Experience").grid(row=2, column=2, padx=15)
        self.experience = ctk.CTkEntry(form, width=250)
        self.experience.grid(row=2, column=3)

        # -------- Row 4 --------

        ctk.CTkLabel(form, text="Skills").grid(row=3, column=0, padx=15, pady=10, sticky="w")
        self.skills = ctk.CTkEntry(form, width=250)
        self.skills.grid(row=3, column=1)

        ctk.CTkLabel(form, text="Certifications").grid(row=3, column=2, padx=15)
        self.certifications = ctk.CTkEntry(form, width=250)
        self.certifications.grid(row=3, column=3)

        # -------- Row 5 --------

        ctk.CTkLabel(form, text="Projects").grid(row=4, column=0, padx=15, pady=10, sticky="w")
        self.projects = ctk.CTkEntry(form, width=250)
        self.projects.grid(row=4, column=1)

        ctk.CTkLabel(form, text="Source").grid(row=4, column=2, padx=15)
        self.source = ctk.CTkComboBox(
            form,
            values=["LinkedIn", "Naukri", "Referral", "Indeed", "Career Page"],
            width=250
        )
        self.source.set("LinkedIn")
        self.source.grid(row=4, column=3)

        # -------- Row 6 --------

        ctk.CTkLabel(form, text="Resume").grid(
            row=5,
            column=0,
            padx=15,
            pady=10,
            sticky="w"
        )

        self.resume = ctk.CTkEntry(form, width=500)
        self.resume.grid(row=5, column=1, columnspan=2, padx=10)

        ctk.CTkButton(
            form,
            text="Choose File",
            width=120,
            command=self.choose_resume
        ).grid(row=5, column=3, padx=10)

        # ================= BUTTONS =================
        
        button_frame = ctk.CTkFrame(
            self.window,
            fg_color="transparent"
            )
            
        button_frame.pack(fill="x", padx=20, pady=20)
            
        ctk.CTkButton(
            button_frame,
            text="Add Candidate",
            width=150,
            command=self.add_candidate
            ).pack(side="left", padx=5)
            
        ctk.CTkButton(
            button_frame,
            text="Update",
            width=150,
            fg_color="#2563EB",
            command=self.update_candidate
            ).pack(side="left", padx=5)
            
        ctk.CTkButton(
            button_frame,
            text="Delete",
            width=150,
            fg_color="#DC2626",
            command=self.delete_candidate
            ).pack(side="left", padx=5)
            
        ctk.CTkButton(
            button_frame,
            text="Clear",
            width=150,
            command=self.clear_fields
            ).pack(side="left", padx=5)
            
        # ================= SEARCH =================
            
        search_frame = ctk.CTkFrame(
                    self.window,
                    fg_color="transparent"
                    )
            
        search_frame.pack(fill="x", padx=20)
            
        self.search = ctk.CTkEntry(
                        search_frame,
                        width=300,
                        placeholder_text="Search Candidate..."
                    )
            
        self.search.pack(side="left")
            
        ctk.CTkButton(
                    search_frame,
                    text="Search",
                    width=100,
                    command=self.search_candidate
                    ).pack(side="left", padx=10)
            
        # ================= TABLE =================
            
        table_frame = ctk.CTkFrame(
                        self.window,
                        fg_color="white",
                        corner_radius=15
                    )
            
        table_frame.pack(
                        fill="both",
                        expand=True,
                        padx=20,
                        pady=20
                    )
            
        columns = (
                    "ID",
                    "Name",
                    "Email",
                    "Phone",
                    "Experience",
                    "Skills"
                )
            
        self.table = ttk.Treeview(
                        table_frame,
                        columns=columns,
                        show="headings",
                        height=12
                    )
            
        for col in columns:
            self.table.heading(col, text=col)
            self.table.column(col, width=180, anchor="center")
            
        self.table.pack(fill="both", expand=True, padx=15, pady=15)
            
        self.table.bind("<ButtonRelease-1>", self.select_candidate)
        

    def choose_resume(self):

        file_path = filedialog.askopenfilename(
            title="Select Resume",
            filetypes=[
                ("PDF Files", "*.pdf"),
                ("Word Documents", "*.docx"),
                ("All Files", "*.*")
            ]
        )

        if file_path:
            self.resume.delete(0, "end")
            self.resume.insert(0, file_path)


        

    def load_candidates(self):
        

        for row in self.table.get_children():
            self.table.delete(row)

        query = """
        SELECT
            candidate_id,
            name,
            email,
            phone,
            experience,
            skills
        FROM candidates
        ORDER BY candidate_id DESC
        """

        rows = self.db.fetch_all(query)

        for row in rows:

            self.table.insert(
                "",
                "end",
                values=(
                    row["candidate_id"],
                    row["name"],
                    row["email"],
                    row["phone"],
                    row["experience"],
                    row["skills"]
                )
            )

    def select_candidate(self, event):

        selected = self.table.focus()

        if not selected:
            return

        values = self.table.item(selected, "values")

        self.selected_id = values[0]

        query = """
        SELECT *
        FROM candidates
        WHERE candidate_id=%s
        """

        row = self.db.fetch_one(query, (self.selected_id,))

        self.clear_fields()

        self.name.insert(0, row["name"])
        self.email.insert(0, row["email"])
        self.phone.insert(0, row["phone"])
        self.education.insert(0, row["education"])
        self.college.insert(0, row["college"])
        self.experience.insert(0, row["experience"])
        self.skills.insert(0, row["skills"])
        self.certifications.insert(0, row["certifications"])
        self.projects.insert(0, row["projects"])
        self.resume.insert(0, row["resume_path"])

        self.source.set(row["source"])


    def add_candidate(self):
        

        try:

            query = """
            INSERT INTO candidates
            (
                name,
                email,
                phone,
                education,
                college,
                experience,
                skills,
                certifications,
                projects,
                source,
                resume_path
            )

            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """

            values = (

                self.name.get(),
                self.email.get(),
                self.phone.get(),
                self.education.get(),
                self.college.get(),
                self.experience.get(),
                self.skills.get(),
                self.certifications.get(),
                self.projects.get(),
                self.source.get(),
                self.resume.get()

            )

            self.db.execute(query, values)

            messagebox.showinfo(
                "Success",
                "Candidate Added Successfully"
            )

            self.clear_fields()

            self.load_candidates()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )


    def update_candidate(self):

        try:

            query = """
            UPDATE candidates
            SET
                name=%s,
                email=%s,
                phone=%s,
                education=%s,
                college=%s,
                experience=%s,
                skills=%s,
                certifications=%s,
                projects=%s,
                source=%s,
                resume_path=%s
            WHERE candidate_id=%s
            """

            values = (

                self.name.get(),
                self.email.get(),
                self.phone.get(),
                self.education.get(),
                self.college.get(),
                self.experience.get(),
                self.skills.get(),
                self.certifications.get(),
                self.projects.get(),
                self.source.get(),
                self.resume.get(),
                self.selected_id

            )

            self.db.execute(query, values)

            messagebox.showinfo(
                "Success",
                "Candidate Updated Successfully"
            )

            self.clear_fields()

            self.load_candidates()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )


    def delete_candidate(self):

        try:

            if not hasattr(self, "selected_id"):

                messagebox.showwarning(
                    "Warning",
                    "Please select a candidate."
                )

                return

            answer = messagebox.askyesno(
                "Delete",
                "Are you sure you want to delete this candidate?"
            )

            if answer:

                query = """
                DELETE FROM candidates
                WHERE candidate_id=%s
                """

                self.db.execute(query, (self.selected_id,))

                messagebox.showinfo(
                    "Success",
                    "Candidate Deleted Successfully"
                )

                self.clear_fields()

                self.load_candidates()

                del self.selected_id

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )


    def search_candidate(self):
        

        keyword = self.search.get()

        for row in self.table.get_children():
            self.table.delete(row)

        query = """
        SELECT
            candidate_id,
            name,
            email,
            phone,
            experience,
            skills
        FROM candidates
        WHERE
            name LIKE %s
            OR email LIKE %s
            OR skills LIKE %s
        ORDER BY candidate_id DESC
        """

        value = "%" + keyword + "%"

        rows = self.db.fetch_all(query, (value, value, value))

        for row in rows:

            self.table.insert(
                "",
                "end",
                values=(
                    row["candidate_id"],
                    row["name"],
                    row["email"],
                    row["phone"],
                    row["experience"],
                    row["skills"]
                )
            )


    def clear_fields(self):
        

        self.name.delete(0, "end")
        self.email.delete(0, "end")
        self.phone.delete(0, "end")
        self.education.delete(0, "end")
        self.college.delete(0, "end")
        self.experience.delete(0, "end")
        self.skills.delete(0, "end")
        self.certifications.delete(0, "end")
        self.projects.delete(0, "end")
        self.resume.delete(0, "end")

        self.source.set("LinkedIn")

if __name__ == "__main__":

    window = ctk.CTk()

    Candidate(window)

    window.mainloop()