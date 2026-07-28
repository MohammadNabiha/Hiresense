import customtkinter as ctk
from tkinter import messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from database import Database

class Analytics:

    def __init__(self, window):

        self.window = window
        self.db = Database()

        self.window.title("HireSense - Analytics")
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
            text="Recruitment Analytics",
            font=("Segoe UI",28,"bold"),
            text_color="#17375E"
        ).pack(side="left", padx=20)

        chart_frame = ctk.CTkFrame(
            self.window,
            fg_color="white",
            corner_radius=15
        )

        chart_frame.pack(fill="both", expand=True, padx=20, pady=20)

        left = ctk.CTkFrame(chart_frame)
        left.pack(side="left", fill="both", expand=True, padx=10, pady=10)

        right = ctk.CTkFrame(chart_frame)
        right.pack(side="right", fill="both", expand=True, padx=10, pady=10)

        self.draw_bar(left)
        self.draw_pie(right)

    def draw_bar(self, frame):

        data = {
            "Candidates": self.db.fetch_one("SELECT COUNT(*) total FROM candidates")["total"],
            "Jobs": self.db.fetch_one("SELECT COUNT(*) total FROM jobs")["total"],
            "Applications": self.db.fetch_one("SELECT COUNT(*) total FROM applications1")["total"]
        }

        fig = plt.Figure(figsize=(5,4))
        ax = fig.add_subplot(111)

        ax.bar(data.keys(), data.values())

        ax.set_title("System Overview")

        canvas = FigureCanvasTkAgg(fig, frame)

        canvas.draw()

        canvas.get_tk_widget().pack(fill="both", expand=True)

    def draw_pie(self, frame):

        query = """
        SELECT status,COUNT(*) total
        FROM applications1
        GROUP BY status
        """

        rows = self.db.fetch_all(query)

        labels = [r["status"] for r in rows]

        values = [r["total"] for r in rows]

        fig = plt.Figure(figsize=(5,4))

        ax = fig.add_subplot(111)

        if values:
            ax.pie(values,
                   labels=labels,
                   autopct="%1.1f%%")

        ax.set_title("Application Status")

        canvas = FigureCanvasTkAgg(fig, frame)

        canvas.draw()

        canvas.get_tk_widget().pack(fill="both", expand=True)


if __name__ == "__main__":

    root = ctk.CTk()

    Analytics(root)

    root.mainloop()