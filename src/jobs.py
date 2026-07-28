import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

from database import Database
from theme import *


class Jobs:

    def __init__(self, window):

        self.window = window

        self.db = Database()

        self.window.title("HireSense - Job Management")

        self.window.state("zoomed")

        self.window.configure(fg_color="#EEF3F9")

        self.create_widgets()

        self.load_jobs()

    # =====================================================
    # CREATE WIDGETS
    # =====================================================

    def create_widgets(self):

    # ---------------- HEADER ----------------

        header = ctk.CTkFrame(
            self.window,
            height=70,
            fg_color="white",
            corner_radius=15
        )

        header.pack(fill="x", padx=20, pady=20)

        title = ctk.CTkLabel(
            header,
            text="Job Management",
            font=("Segoe UI", 28, "bold"),
            text_color="#17375E"
        )

        title.pack(side="left", padx=20)

        # ---------------- FORM ----------------

        form = ctk.CTkFrame(
            self.window,
            fg_color="white",
            corner_radius=15
        )

        form.pack(fill="x", padx=20)

        # Row 1

        ctk.CTkLabel(form, text="Job Title").grid(row=0, column=0, padx=15, pady=15, sticky="w")

        self.job_title = ctk.CTkEntry(form, width=220)
        self.job_title.grid(row=0, column=1)

        ctk.CTkLabel(form, text="Department").grid(row=0, column=2, padx=15)

        self.department = ctk.CTkEntry(form, width=220)
        self.department.grid(row=0, column=3)

        # Row 2

        ctk.CTkLabel(form, text="Experience").grid(row=1, column=0, padx=15, pady=15, sticky="w")

        self.experience = ctk.CTkEntry(form, width=220)
        self.experience.grid(row=1, column=1)

        ctk.CTkLabel(form, text="Skills").grid(row=1, column=2, padx=15)

        self.skills = ctk.CTkEntry(form, width=220)
        self.skills.grid(row=1, column=3)

        # Row 3

        ctk.CTkLabel(form, text="Salary").grid(row=2, column=0, padx=15, pady=15, sticky="w")

        self.salary = ctk.CTkEntry(form, width=220)
        self.salary.grid(row=2, column=1)

        ctk.CTkLabel(form, text="Location").grid(row=2, column=2, padx=15)

        self.location = ctk.CTkEntry(form, width=220)
        self.location.grid(row=2, column=3)

        # Row 4

        ctk.CTkLabel(form, text="Vacancies").grid(row=3, column=0, padx=15, pady=15, sticky="w")

        self.vacancies = ctk.CTkEntry(form, width=220)
        self.vacancies.grid(row=3, column=1)

        ctk.CTkLabel(form, text="Deadline").grid(row=3, column=2, padx=15)

        self.deadline = ctk.CTkEntry(
            form,
            width=220,
            placeholder_text="YYYY-MM-DD"
        )

        self.deadline.grid(row=3, column=3)

        # Row 5

        ctk.CTkLabel(form, text="Status").grid(row=4, column=0, padx=15, pady=15, sticky="w")

        self.status = ctk.CTkComboBox(
        form,
        values=["Open", "Closed"],
        width=220
        )

        self.status.set("Open")

        self.status.set("Active")
        self.status.grid(row=4, column=1)

        # Description

        ctk.CTkLabel(form, text="Description").grid(row=5, column=0, padx=15, pady=15, sticky="nw")

        self.description = ctk.CTkTextbox(
            form,
            width=520,
            height=100
        )

        self.description.grid(
            row=5,
            column=1,
            columnspan=3,
            padx=10,
            pady=10
        )

        # ---------------- BUTTONS ----------------

        button_frame = ctk.CTkFrame(
            self.window,
            fg_color="transparent"
        )

        button_frame.pack(fill="x", padx=20, pady=20)

        ctk.CTkButton(
            button_frame,
            text="Add Job",
            width=140,
            command=self.add_job
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            button_frame,
            text="Update",
            width=140,
            fg_color="#2563EB",
            command=self.update_job
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            button_frame,
            text="Delete",
            width=140,
            fg_color="#DC2626",
            command=self.delete_job
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            button_frame,
            text="Clear",
            width=140,
            command=self.clear_fields
        ).pack(side="left", padx=5)

        # ---------------- SEARCH ----------------

        search_frame = ctk.CTkFrame(
            self.window,
            fg_color="transparent"
        )

        search_frame.pack(fill="x", padx=20)

        self.search = ctk.CTkEntry(
            search_frame,
            width=300,
            placeholder_text="Search Job..."
        )

        self.search.pack(side="left")

        ctk.CTkButton(
            search_frame,
            text="Search",
            width=100,
            command=self.search_job
        ).pack(side="left", padx=10)

        # ---------------- TABLE ----------------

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
            "Job Title",
            "Department",
            "Experience",
            "Salary",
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
            self.table.column(col, width=170, anchor="center")

        self.table.pack(fill="both", expand=True, padx=15, pady=15)


    def add_job(self):

        try:

            query = """
            INSERT INTO jobs
            (
                job_title,
                department,
                experience_required,
                required_skills,
                salary,
                location,
                vacancies,
                deadline,
                status,
                job_description
            )

            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """

            values = (

                self.job_title.get(),
                self.department.get(),
                self.experience.get(),
                self.skills.get(),
                self.salary.get(),
                self.location.get(),
                self.vacancies.get(),
                self.deadline.get(),
                self.status.get(),
                self.description.get("1.0", "end")

            )

            self.db.execute(query, values)

            messagebox.showinfo(
                "Success",
                "Job Added Successfully"
            )

            self.clear_fields()

            self.load_jobs()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    def load_jobs(self):

        for row in self.table.get_children():
            self.table.delete(row)

        query = """
            SELECT
                job_id,
                job_title,
                department,
                experience_required,
                salary,
                status
            FROM jobs
            ORDER BY job_id DESC
            """

        rows = self.db.fetch_all(query)

        for row in rows:

            self.table.insert(

                "",

                "end",

                values=(

                    row["job_id"],
                    row["job_title"],
                    row["department"],
                    row["experience_required"],
                    row["salary"],
                    row["status"]

                )

            )


    def clear_fields(self):

        self.job_title.delete(0, "end")

        self.department.delete(0, "end")

        self.experience.delete(0, "end")

        self.skills.delete(0, "end")

        self.salary.delete(0, "end")

        self.location.delete(0, "end")

        self.vacancies.delete(0, "end")

        self.deadline.delete(0, "end")

        self.description.delete("1.0", "end")

        self.status.set("Open")

    def update_job(self):
        pass


    def delete_job(self):
        pass


    def search_job(self):
        pass


if __name__ == "__main__":

    window = ctk.CTk()

    Jobs(window)

    window.mainloop()