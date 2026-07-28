import traceback

import customtkinter as ctk
from tkinter import ttk, messagebox

import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from database import Database
from theme import *

from jobs import Jobs
from candidates import Candidate
from applications1 import Applications
from analytics import Analytics
from reports import Reports
from resume_parser import ResumeParser
from recommendation import Recommendation


class Dashboard:

    def __init__(self, window, user):

        self.window = window
        self.user = user
        self.db = Database()

        self.window.title("HireSense - AI Recruitment Dashboard")
        self.window.state("zoomed")
        self.window.configure(fg_color="#EEF3F9")

        self.create_layout()

        self.load_dashboard()


    # ======================================================
    # MAIN LAYOUT
    # ======================================================

    def create_layout(self):

        # Sidebar

        self.sidebar = ctk.CTkFrame(
            self.window,
            width=240,
            fg_color="#17375E",
            corner_radius=0
        )

        self.sidebar.pack(side="left", fill="y")

        # Main Content

        self.content = ctk.CTkFrame(
            self.window,
            fg_color="#EEF3F9",
            corner_radius=0
        )

        self.content.pack(
            side="right",
            fill="both",
            expand=True
        )

        # Load Sections

        self.create_sidebar()

        self.create_header()

        self.create_statistics()

        self.create_graph_area()

        self.create_ai_panel()

        self.create_recent_table()

    # ======================================================
    # SIDEBAR
    # ======================================================

    def create_sidebar(self):

        logo = ctk.CTkLabel(
            self.sidebar,
            text="HireSense",
            font=("Segoe UI",30,"bold"),
            text_color="white"
        )

        logo.pack(pady=(30,5))

        subtitle = ctk.CTkLabel(
            self.sidebar,
            text="AI Recruitment Platform",
            font=("Segoe UI",13),
            text_color="#DCE8FF"
        )

        subtitle.pack(pady=(0,30))

        buttons = [

        ("🏠 Dashboard", self.open_dashboard),
        ("💼 Jobs", self.open_jobs),
        ("👥 Candidates", self.open_candidates),
        ("📄 Applications", self.open_applications),
        ("📂 Resume Parser", self.open_resume),
        ("🤖 AI Ranking", self.open_ai),
        ("📊 Analytics", self.open_analytics),
        ("📑 Reports", self.open_reports),
        ("⚙ Settings", self.open_settings)

        ]

        for text, command in buttons:

            ctk.CTkButton(

                self.sidebar,

                text=text,

                width=200,

                height=42,

                fg_color="transparent",

                hover_color="#2F5D92",

                anchor="w",

                command=command

            ).pack(pady=6)

        logout = ctk.CTkButton(

            self.sidebar,

            text="Logout",

            width=200,

            height=42,

            fg_color="#D62828",

            hover_color="#B71C1C",

            command=self.logout

        )

        logout.pack(side="bottom", pady=25)

    def create_header(self):

        self.header = ctk.CTkFrame(
            self.content,
            height=75,
            fg_color="white",
            corner_radius=15
        )

        self.header.pack(
            fill="x",
            padx=20,
            pady=20
        )

        title = ctk.CTkLabel(
            self.header,
            text="Recruitment Dashboard",
            font=("Segoe UI",28,"bold"),
            text_color="#17375E"
        )

        title.pack(side="left", padx=20)

        self.search_entry = ctk.CTkEntry(
            self.header,
            width=280,
            height=38,
            placeholder_text="Search Candidate..."
        )

        self.search_entry.pack(side="left", padx=20)

        search_btn = ctk.CTkButton(
            self.header,
            text="Search",
            width=90,
            command=self.search_candidate
        )

        search_btn.pack(side="left")

        refresh_btn = ctk.CTkButton(
            self.header,
            text="Refresh",
            width=90,
            fg_color="#2563EB",
            hover_color="#1E4DB7",
            command=self.load_dashboard
        )

        refresh_btn.pack(side="right", padx=10)

        profile = ctk.CTkLabel(
            self.header,
            text=f"👤 {self.user['full_name']}",
            font=("Segoe UI",15,"bold")
        )

        profile.pack(side="right", padx=20)


    # ======================================================
    # KPI CARDS
    # ======================================================

    def create_statistics(self):

        self.stats_frame = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )

        self.stats_frame.pack(
            fill="x",
            padx=20,
            pady=(0, 15)
        )

        self.jobs_value = self.create_card(
            self.stats_frame,
            "Total Jobs",
            "#2563EB"
        )

        self.candidates_value = self.create_card(
            self.stats_frame,
            "Candidates",
            "#10B981"
        )

        self.applications_value = self.create_card(
            self.stats_frame,
            "Applications",
            "#F59E0B"
        )

        self.selected_value = self.create_card(
            self.stats_frame,
            "Selected",
            "#14B814"
        )

        self.pending_value = self.create_card(
            self.stats_frame,
            "Pending",
            "#FB923C"
        )

        self.rejected_value = self.create_card(
            self.stats_frame,
            "Rejected",
            "#DC2626"
        )


    def create_card(self, parent, title, color):

        card = ctk.CTkFrame(
            parent,
            width=175,
            height=110,
            fg_color="white",
            corner_radius=15
        )

        card.pack(
            side="left",
            padx=8
        )

        card.pack_propagate(False)

        title_label = ctk.CTkLabel(
            card,
            text=title,
            font=("Segoe UI", 14)
        )

        title_label.pack(pady=(15, 5))

        value_label = ctk.CTkLabel(
            card,
            text="0",
            font=("Segoe UI", 30, "bold"),
            text_color=color
        )

        value_label.pack()

        bottom_line = ctk.CTkFrame(
            card,
            height=4,
            fg_color=color
        )

        bottom_line.pack(
            side="bottom",
            fill="x"
        )

        return value_label

    # ======================================================
    # GRAPH AREA
    # ======================================================

    def create_graph_area(self):


        self.graph_frame = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )

        self.graph_frame.pack(
            fill="x",
            padx=20,
            pady=15
        )

        self.left_graph = ctk.CTkFrame(
            self.graph_frame,
            width=550,
            height=300,
            fg_color="white",
            corner_radius=15
        )

        self.left_graph.pack(
            side="left",
            padx=(0,10)
        )

        self.left_graph.pack_propagate(False)

        self.right_graph = ctk.CTkFrame(
            self.graph_frame,
            width=550,
            height=300,
            fg_color="white",
            corner_radius=15
        )

        self.right_graph.pack(
            side="left",
            padx=(10,0)
        )

        self.right_graph.pack_propagate(False)

        self.draw_graphs()


    def draw_graphs(self):

        for widget in self.left_graph.winfo_children():
            widget.destroy()

        for widget in self.right_graph.winfo_children():
            widget.destroy()

        # ==========================================
        # GRAPH 1 : Applications by Status
        # ==========================================

        query = """
        SELECT status, COUNT(*) AS total
        FROM applications1
        GROUP BY status
        """

        result = self.db.fetch_all(query)

        status = []
        counts = []

        for row in result:
            status.append(row["status"])
            counts.append(row["total"])

        fig = plt.Figure(figsize=(5,3), dpi=100)
        ax = fig.add_subplot(111)

        ax.bar(status, counts)

        ax.set_title("Applications by Status")
        ax.set_ylabel("Candidates")

        canvas = FigureCanvasTkAgg(fig, self.left_graph)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

        # ==========================================
        # GRAPH 2 : Jobs by Department
        # ==========================================

        query = """
        SELECT department, COUNT(*) AS total
        FROM jobs
        GROUP BY department
        """

        result = self.db.fetch_all(query)

        department = []
        jobs = []

        for row in result:
            department.append(row["department"])
            jobs.append(row["total"])

        fig2 = plt.Figure(figsize=(5,3), dpi=100)
        ax2 = fig2.add_subplot(111)

        if jobs:
            ax2.pie(
            jobs,
            labels=department,
            autopct="%1.1f%%"
            )
        else:
            ax2.text(
                0.5,
                0.5,
                "No Data",
                ha="center",
                va="center",
                fontsize=14
            )

        ax2.set_title("Jobs by Department")

        canvas2 = FigureCanvasTkAgg(fig2, self.right_graph)
        canvas2.draw()
        canvas2.get_tk_widget().pack(fill="both", expand=True)


    # ======================================================
    # AI INSIGHTS PANEL
    # ======================================================

    def create_ai_panel(self):

        self.ai_frame = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )

        self.ai_frame.pack(
            fill="x",
            padx=20,
            pady=(0,15)
        )

        # Left Panel
        self.ai_card = ctk.CTkFrame(
            self.ai_frame,
            width=420,
            height=220,
            fg_color="white",
            corner_radius=15
        )

        self.ai_card.pack(
            side="left",
            padx=(0,10)
        )

        self.ai_card.pack_propagate(False)

        title = ctk.CTkLabel(
            self.ai_card,
            text="🤖 AI Hiring Insights",
            font=("Segoe UI",18,"bold"),
            text_color="#17375E"
        )

        title.pack(anchor="w", padx=20, pady=(20,10))

        self.ai_text = ctk.CTkTextbox(
            self.ai_card,
            width=370,
            height=140
        )

        self.ai_text.pack(padx=20)

        self.ai_text.insert(
                    "1.0",
                    """• Hiring trend is increasing.

        • Python is the most demanded skill.

        • 82% candidates passed technical screening.

        • AI Recommendation:
        Focus on candidates having Python + SQL + Communication."""
        )

        self.ai_text.configure(state="disabled")



    # ======================================================
    # RECENT APPLICATIONS TABLE
    # ======================================================

    def create_recent_table(self):

        table_frame = ctk.CTkFrame(
            self.content,
            fg_color="white",
            corner_radius=15
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0,20)
        )

        heading = ctk.CTkLabel(
            table_frame,
            text="Recent Applications",
            font=("Segoe UI",20,"bold"),
            text_color="#17375E"
        )

        heading.pack(anchor="w", padx=20, pady=15)

        columns = (
            "ID",
            "Candidate",
            "Job",
            "Experience",
            "Score",
            "Status"
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=10
        )

        for col in columns:
            self.table.heading(col, text=col)
            self.table.column(col, width=150, anchor="center")

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview
        )

        self.table.configure(
            yscrollcommand=scrollbar.set
        )

        self.table.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(20,0),
            pady=(0,20)
        )

        scrollbar.pack(
            side="right",
            fill="y",
            padx=(0,20),
            pady=(0,20)
        )


    # ======================================================
    # LOAD DASHBOARD DATA
    # ======================================================

    def load_dashboard(self):

        try:

            # ---------------- KPI ----------------

            jobs = self.db.fetch_one(
                "SELECT COUNT(*) AS total FROM jobs"
            )["total"]

            candidates = self.db.fetch_one(
                "SELECT COUNT(*) AS total FROM candidates"
            )["total"]

            applications = self.db.fetch_one(
                "SELECT COUNT(*) AS total FROM applications1"
            )["total"]

            selected = self.db.fetch_one(
                "SELECT COUNT(*) AS total FROM applications1 WHERE status='Selected'"
            )["total"]

            pending = self.db.fetch_one(
                """
                SELECT COUNT(*) AS total
                FROM applications1
                WHERE status IN ('Applied', 'Shortlisted', 'Interview')
                """
            )["total"]

            rejected = self.db.fetch_one(
                "SELECT COUNT(*) AS total FROM applications1 WHERE status='Rejected'"
            )["total"]

            self.jobs_value.configure(text=jobs)
            self.candidates_value.configure(text=candidates)
            self.applications_value.configure(text=applications)
            self.selected_value.configure(text=selected)
            self.pending_value.configure(text=pending)
            self.rejected_value.configure(text=rejected)

            # ---------------- TABLE ----------------

            for item in self.table.get_children():
                self.table.delete(item)

            query = """
            SELECT

                a.application_id,
                c.name,
                j.job_title,
                c.experience,
                a.status

            FROM applications1     a

            JOIN candidates c
            ON a.candidate_id = c.candidate_id

            JOIN jobs j
            ON a.job_id = j.job_id

            ORDER BY a.application_id DESC
            """

            rows = self.db.fetch_all(query)

            for row in rows:

                score = "--"

                self.table.insert(
                    "",
                    "end",
                    values=(
                        row["application_id"],
                        row["name"],
                        row["job_title"],
                        row["experience"],
                        score,
                        row["status"]
                    )
                )
            self.draw_graphs()

            import traceback

        except Exception:
            traceback.print_exc()
            messagebox.showerror(
                "Database Error",
                traceback.format_exc()
            )


    # ======================================================
    # SEARCH
    # ======================================================

    def search_candidate(self):

        keyword = self.search_entry.get().lower()

        for item in self.table.get_children():

            values = self.table.item(item)["values"]

            if keyword in str(values).lower():

                self.table.selection_set(item)

                self.table.focus(item)

                self.table.see(item)

                return

        messagebox.showinfo(
            "Search",
            "Candidate not found."
        )


    # ======================================================
    # LOGOUT
    # ======================================================

    def logout(self):

        if messagebox.askyesno("Logout","Do you want to logout?"):

            self.window.destroy()

            from login import LoginApp

            LoginApp().run()


    # ======================================================
    # PLACEHOLDER METHODS
    # ======================================================

    def open_dashboard(self):
        self.load_dashboard()

    def open_jobs(self):

        win = ctk.CTkToplevel(self.window)

        Jobs(win)


    def open_candidates(self):

        win = ctk.CTkToplevel(self.window)

        Candidate(win)


    def open_applications(self):

        win = ctk.CTkToplevel(self.window)

        Applications(win)


    def open_resume(self):

        win = ctk.CTkToplevel(self.window)

        ResumeParser(win)


    def open_ai(self):

        win = ctk.CTkToplevel(self.window)

        Recommendation(win)


    def open_analytics(self):

        win = ctk.CTkToplevel(self.window)

        Analytics(win)


    def open_reports(self):

        win = ctk.CTkToplevel(self.window)

        Reports(win)


    def open_settings(self):

        messagebox.showinfo(
            "Settings",
            """
            HireSense v1.0

            Developer : Sreeja
            Theme : Light
            Database : MySQL
            Framework : CustomTkinter

            Settings will be available in future updates.
            """
            )

# ==========================================
# TEST DASHBOARD
# ==========================================

if __name__ == "__main__":

    window = ctk.CTk()

    user = {
        "full_name": "Admin"
    }

    Dashboard(window, user)

    window.mainloop()