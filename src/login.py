import customtkinter as ctk
from tkinter import messagebox

from database import Database
from theme import *


class LoginApp:

    def __init__(self):

        self.db = Database()

        self.window = ctk.CTk()

        self.window.title("HireSense")

        self.window.geometry("1000x650")

        self.window.resizable(False, False)

        self.window.configure(fg_color=BACKGROUND)

        self.create_widgets()

    def create_widgets(self):

        # Title
        title = ctk.CTkLabel(
            self.window,
            text="HireSense",
            font=("Segoe UI", 34, "bold"),
            text_color=PRIMARY
        )


        title.pack(pady=(50, 5))

        # Subtitle
        subtitle = ctk.CTkLabel(
            self.window,
            text="AI Recruitment Intelligence Platform",
            font=("Segoe UI", 18),
            text_color=LIGHT_TEXT
        )

        subtitle.pack(pady=(0, 40))

        # Login Frame
        self.login_frame = ctk.CTkFrame(
        self.window,
        width=450,
        height=360,
        corner_radius=20,
        fg_color="white",
        border_width=1,
        border_color="#D6D6D6"
        )

        self.login_frame.pack()

        self.login_frame.pack_propagate(False)

        # Username Label
        username_label = ctk.CTkLabel(
            self.login_frame,
            text="Username",
            font=("Segoe UI", 15)
        )

        username_label.pack(pady=(30, 5))

        # Username Entry
        self.username = ctk.CTkEntry(
            self.login_frame,
            width=320,
            height=40,
            placeholder_text="Enter Username"
        )

        self.username.pack()

        # Password Label
        password_label = ctk.CTkLabel(
            self.login_frame,
            text="Password",
            font=("Segoe UI", 15)
        )

        password_label.pack(pady=(20, 5))

        # Password Entry
        self.password = ctk.CTkEntry(
            self.login_frame,
            width=320,
            height=40,
            show="*",
            placeholder_text="Enter Password"
        )

        self.password.pack()
        self.show_password = ctk.BooleanVar()

        show_password = ctk.CTkCheckBox(
            self.login_frame,
            text="Show Password",
            variable=self.show_password,
            command=self.toggle_password
            )

        show_password.pack(pady=(10,5))

        # Login Button
        login_button = ctk.CTkButton(
            self.login_frame,
            text="Login",
            width=320,
            height=42,
            fg_color=BUTTON,
            hover_color=BUTTON_HOVER,
            command=self.login
        )

        login_button.pack(pady=30)
        footer = ctk.CTkLabel(
        self.window,
        text="© 2026 HireSense AI Recruitment Platform",
        font=("Segoe UI",12),
        text_color="gray"
    )

        footer.pack(side="bottom", pady=20)

    def login(self):

        username = self.username.get().strip()
        password = self.password.get().strip()

        if username == "" or password == "":
            messagebox.showwarning(
                "Missing Information",
                "Please enter both username and password."
            )
            return

        query = """
        SELECT *
        FROM users
        WHERE username=%s
        AND password=%s
        AND is_active=1
        """

        try:

            user = self.db.fetch_one(query, (username, password))

            if user:

                from dashboard import Dashboard

                self.window.destroy()

                dashboard_window = ctk.CTk()

                Dashboard(dashboard_window, user)

                dashboard_window.mainloop()

            else:

                messagebox.showerror(
                    "Login Failed",
                    "Invalid Username or Password"
                )

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )

    def toggle_password(self):

        if self.show_password.get():

            self.password.configure(show="")

        else:

            self.password.configure(show="*")

    def run(self):

        self.window.mainloop()


if __name__ == "__main__":

    app = LoginApp()

    app.run()