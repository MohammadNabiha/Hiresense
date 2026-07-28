import customtkinter as ctk
from tkinter import ttk

from database import Database


class Recommendation:

    def __init__(self, window):

        self.window = window
        self.db = Database()

        self.window.title("HireSense - AI Candidate Ranking")
        self.window.state("zoomed")
        self.window.configure(fg_color="#EEF3F9")

        self.create_widgets()
        self.load_candidates()

    def create_widgets(self):

        header = ctk.CTkFrame(self.window, height=70, fg_color="white")
        header.pack(fill="x", padx=20, pady=20)

        ctk.CTkLabel(
            header,
            text="AI Candidate Ranking",
            font=("Segoe UI", 34, "bold")
        ).pack(side="left", padx=20)

        columns = (
            "ID",
            "Candidate",
            "Experience",
            "AI Score",
            "Recommendation"
        )

        style = ttk.Style()

        style.theme_use("default")

        style.configure(
            "Treeview",
            font=("Segoe UI", 13),
            rowheight=32
        )

        style.configure(
            "Treeview.Heading",
            font=("Segoe UI", 15, "bold")
        )

        self.table = ttk.Treeview(
            self.window,
            columns=columns,
            show="headings",
            height=18
        )

        for col in columns:
            self.table.heading(col, text=col)
            self.table.column(
                col,
                width=250,
                anchor="center"
            )

        self.table.pack(fill="both", expand=True, padx=20, pady=20)

    def load_candidates(self):

        query = """
        SELECT candidate_id,
               name,
               experience
        FROM candidates
        ORDER BY experience DESC
        """

        rows = self.db.fetch_all(query)

        for row in rows:

            score = min(row["experience"] * 10, 100)

            if score >= 80:
                recommendation = "Highly Recommended"
            elif score >= 50:
                recommendation = "Recommended"
            else:
                recommendation = "Consider"

            self.table.insert(
                "",
                "end",
                values=(
                    row["candidate_id"],
                    row["name"],
                    row["experience"],
                    score,
                    recommendation
                )
            )


if __name__ == "__main__":

    root = ctk.CTk()
    Recommendation(root)
    root.mainloop()