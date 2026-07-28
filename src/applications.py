import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

from database import Database
from theme import *
class Applications:

    def __init__(self, window):

        self.window = window
        self.db = Database()

        self.window.title("HireSense - Applications")
        self.window.state("zoomed")
        self.window.configure(fg_color="#EEF3F9")

        self.create_widgets()

        self.load_comboboxes()      # <-- Add this line

        self.load_applications()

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
            text="Application Management",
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

        # Candidate

        ctk.CTkLabel(form, text="Candidate").grid(
            row=0,
            column=0,
            padx=15,
            pady=15,
            sticky="w"
        )

        self.candidate = ctk.CTkComboBox(
            form,
            width=250,
            values=[]
        )

        self.candidate.grid(row=0, column=1)

        # Job

        ctk.CTkLabel(form, text="Job").grid(
            row=0,
            column=2,
            padx=15
        )

        self.job = ctk.CTkComboBox(
            form,
            width=250,
            values=[]
        )

        self.job.grid(row=0, column=3)

        # Status

        ctk.CTkLabel(form, text="Status").grid(
            row=1,
            column=0,
            padx=15,
            pady=15,
            sticky="w"
        )

        self.status = ctk.CTkComboBox(
            form,
            width=250,
            values=[
                "Applied",
                "Shortlisted",
                "Interview",
                "Selected",
                "Rejected"
            ]
        )

        self.status.set("Applied")

        self.status.grid(row=1, column=1)

        # ================= BUTTONS =================

        button_frame = ctk.CTkFrame(
            self.window,
            fg_color="transparent"
        )

        button_frame.pack(fill="x", padx=20, pady=20)

        ctk.CTkButton(
            button_frame,
            text="Add Application",
            width=160,
            command=self.add_application
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            button_frame,
            text="Update",
            width=120,
            fg_color="#2563EB",
            command=self.update_application
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            button_frame,
            text="Delete",
            width=120,
            fg_color="#DC2626",
            command=self.delete_application
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            button_frame,
            text="Clear",
            width=120,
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
            command=self.search_application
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
            "Candidate",
            "Job",
            "Status"
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=15
        )

        for col in columns:
            self.table.heading(col, text=col)
            self.table.column(col, width=220, anchor="center")

        self.table.pack(fill="both", expand=True, padx=15, pady=15)

        self.table.bind("<ButtonRelease-1>", self.select_application)

    def load_comboboxes(self):

        candidates = self.db.fetch_all(
            "SELECT candidate_id, name FROM candidates"
        )

        print(candidates)

        self.candidate_map = {}

        candidate_names = []

        for row in candidates:
            print(row) 
            candidate_names.append(row["name"])
            self.candidate_map[row["name"]] = row["candidate_id"]
        print(candidate_names) 

        self.candidate.configure(values=candidate_names)

        jobs = self.db.fetch_all(
            "SELECT job_id, job_title FROM jobs"
        )

        print(jobs)


        self.job_map = {}

        job_titles = []

        for row in jobs:
            print(row)  
            job_titles.append(row["job_title"])
            self.job_map[row["job_title"]] = row["job_id"]

        print(job_titles)       

        self.job.configure(values=job_titles)

    def add_application(self):
        

        try:

            candidate_name = self.candidate.get()
            job_title = self.job.get()
            status = self.status.get()

            if candidate_name == "" or job_title == "":
                messagebox.showwarning(
                    "Warning",
                    "Please select Candidate and Job."
                )
                return

            candidate_id = self.candidate_map[candidate_name]
            job_id = self.job_map[job_title]

            query = """
            INSERT INTO applications
            (
                candidate_id,
                job_id,
                status
            )
            VALUES (%s, %s, %s)
            """

            self.db.execute(
                query,
                (
                    candidate_id,
                    job_id,
                    status
                )
            )

            messagebox.showinfo(
                "Success",
                "Application Added Successfully."
            )

            self.load_applications()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )


    def select_application(self, event):
        pass


    def search_application(self):
        pass


    def update_application(self):
        pass


    def delete_application(self):
        pass


    def clear_fields(self):
        pass


    def load_applications(self):
        for row in self.table.get_children():
            self.table.delete(row)

        query = """
        SELECT

            a.application_id,
            c.name,
            j.job_title,
            a.status

        FROM applications a

        JOIN candidates c
        ON a.candidate_id = c.candidate_id

        JOIN jobs j
        ON a.job_id = j.job_id

        ORDER BY a.application_id DESC
        """

        rows = self.db.fetch_all(query)
        print("Applications returned:", rows)
        print("Number of rows:", len(rows))

        for row in rows:

            self.table.insert(
                "",
                "end",
                values=(
                    row["application_id"],
                    row["name"],
                    row["job_title"],
                    row["status"]
                )
            )

if __name__ == "__main__":

    window = ctk.CTk()

    Applications(window)

    window.mainloop()     