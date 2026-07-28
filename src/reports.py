import customtkinter as ctk
from tkinter import messagebox
import pandas as pd
import os
from openpyxl import Workbook

from database import Database


class Reports:

    def __init__(self, window):

        self.window = window
        self.db = Database()

        self.window.title("HireSense - Reports")
        self.window.state("zoomed")
        self.window.configure(fg_color="#EEF3F9")

        # Create reports folder automatically
        os.makedirs("reports", exist_ok=True)

        self.create_widgets()

    # =======================================
    # UI
    # =======================================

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
            text="Reports Center",
            font=("Segoe UI", 28, "bold"),
            text_color="#17375E"
        ).pack(side="left", padx=20)

        body = ctk.CTkFrame(
            self.window,
            fg_color="white",
            corner_radius=15
        )

        body.pack(fill="both", expand=True, padx=20, pady=20)

        ctk.CTkLabel(
            body,
            text="Export Recruitment Reports",
            font=("Segoe UI", 22, "bold")
        ).pack(pady=30)

        ctk.CTkButton(
            body,
            text="Export Candidates Report",
            width=300,
            height=45,
            command=self.export_candidates
        ).pack(pady=10)

        ctk.CTkButton(
            body,
            text="Export Jobs Report",
            width=300,
            height=45,
            command=self.export_jobs
        ).pack(pady=10)

        '''ctk.CTkButton(
            body,
            text="Export Applications Report",
            width=300,
            height=45,
            command=self.export_applications
        ).pack(pady=10)'''

    # =======================================
    # EXPORT CANDIDATES
    # =======================================


    import os
    os.makedirs("reports", exist_ok=True)
    def export_candidates(self):

        rows = self.db.fetch_all("SELECT * FROM candidates")
        folder = os.path.join(os.path.dirname(__file__), "reports")
        os.makedirs(folder, exist_ok=True)

        if not rows:
            messagebox.showwarning("Warning", "No candidate data found.")
            return

        os.makedirs("reports", exist_ok=True)

        wb = Workbook()
        ws = wb.active
        ws.title = "Candidates"

        ws.append(list(rows[0].keys()))

        for row in rows:
            ws.append(list(row.values()))

        file_path = os.path.join(folder, "Candidates_Report.xlsx")
        wb.save(file_path)
        os.startfile(file_path)

        messagebox.showinfo(
            "Success",
            f"Report saved successfully.\n\n{file_path}"
        )

    # =======================================
    # EXPORT JOBS
    # =======================================
    
    import os
    os.makedirs("reports", exist_ok=True)
    def export_jobs(self):

        rows = self.db.fetch_all("SELECT * FROM jobs")
        folder = os.path.join(os.path.dirname(__file__), "reports")
        os.makedirs(folder, exist_ok=True)

        if not rows:
            messagebox.showwarning("Warning", "No jobs found.")
            return

        os.makedirs("reports", exist_ok=True)

        wb = Workbook()
        ws = wb.active
        ws.title = "Jobs"

        ws.append(list(rows[0].keys()))

        for row in rows:
            ws.append(list(row.values()))

        file_path = os.path.join(folder, "Jobs_Report.xlsx")
        wb.save(file_path)
        os.startfile(file_path) 

        messagebox.showinfo(
            "Success",
            f"Report saved successfully.\n\n{file_path}"
        )

    # =======================================
    # EXPORT APPLICATIONS
    # =======================================
'''
    import os
    os.makedirs("reports", exist_ok=True)
    def export_applications(self):

        try:

            query = """
            SELECT
                a.application_id,
                c.name AS Candidate,
                j.job_title AS Job,
                a.status
            FROM applications1 a
            JOIN candidates c
                ON a.candidate_id = c.candidate_id
            JOIN jobs j
                ON a.job_id = j.job_id
            """

            rows = self.db.fetch_all(query)
            folder = os.path.join(os.path.dirname(__file__), "reports")
            os.makedirs(folder, exist_ok=True)

            print(rows)
            print(len(rows))
            if not rows:
                messagebox.showwarning(
                    "Warning",
                    "No applications found."
                )
                return

            os.makedirs("reports", exist_ok=True)

            wb = Workbook()
            ws = wb.active
            ws.title = "Applications"

            ws.append(list(rows[0].keys()))

            for row in rows:
                ws.append(list(row.values()))

            file_path = os.path.join(folder, "Applications_Report.xlsx")
            wb.save(file_path)
            os.startfile(file_path)
            import os
            os.startfile(file_path)

            messagebox.showinfo(
                "Success",
                f"Report saved successfully.\n\n{file_path}"
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )
''' 

if __name__ == "__main__":

    root = ctk.CTk()

    Reports(root)

    root.mainloop()