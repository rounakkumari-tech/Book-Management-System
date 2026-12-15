
import tkinter as tk
from tkinter import messagebox
from pathlib import Path

from service.auth_service import AuthService


class LoginView:

    def __init__(self, root, on_login_success):

        self.root = root
        self.on_login_success = on_login_success

        self.root.configure(bg="white")

        self.create_widgets()

    def create_widgets(self):

        # Main container
        main_frame = tk.Frame(
            self.root,
            bg="white"
        )
        main_frame.pack(fill="both", expand=True)

        # LEFT PANEL
        left_frame = tk.Frame(
            main_frame,
            bg="#eaf3fc",
            width=600
        )
        left_frame.pack(
            side="left",
            fill="both",
            expand=True
        )
        left_frame.pack_propagate(False)

        # Load illustration
        image_path = (
            Path(__file__).resolve().parent.parent
            / "assets"
            / "book_library_illustration.png"
        )

        try:
            self.illustration = tk.PhotoImage(
                file=str(image_path)
            )

            image_label = tk.Label(
                left_frame,
                image=self.illustration,
                bg="#eaf3fc"
            )
            image_label.pack(
                fill="both",
                expand=True
            )

        except tk.TclError:
            tk.Label(
                left_frame,
                text="Book Library Illustration",
                bg="#eaf3fc",
                fg="#263b63",
                font=("Arial", 18)
            ).pack(expand=True)

        # RIGHT PANEL
        right_frame = tk.Frame(
            main_frame,
            bg="white",
            width=600
        )
        right_frame.pack(
            side="right",
            fill="both",
            expand=True
        )
        right_frame.pack_propagate(False)

        # Login form
        form_frame = tk.Frame(
            right_frame,
            bg="white",
            width=380
        )
        form_frame.place(
            relx=0.5,
            rely=0.48,
            anchor="center"
        )

        # Heading (no branding)
        tk.Label(
            form_frame,
            text="Welcome back!",
            font=("Arial", 24, "bold"),
            fg="#101f55",
            bg="white"
        ).pack(pady=(0, 8))

        tk.Label(
            form_frame,
            text="Please login to your account.",
            font=("Arial", 11),
            fg="#999999",
            bg="white"
        ).pack(pady=(0, 40))

        # Username
        tk.Label(
            form_frame,
            text="Username",
            font=("Arial", 10),
            fg="#444444",
            bg="white"
        ).pack(anchor="w")

        username_frame = tk.Frame(
            form_frame,
            bg="#999999",
            height=1
        )
        username_frame.pack(fill="x", pady=(8, 30))

        self.username_entry = tk.Entry(
            username_frame,
            font=("Arial", 12),
            bd=0,
            relief="flat",
            bg="white"
        )
        self.username_entry.pack(
            fill="x",
            ipady=7
        )

        # Password
        tk.Label(
            form_frame,
            text="Password",
            font=("Arial", 10),
            fg="#444444",
            bg="white"
        ).pack(anchor="w")

        password_frame = tk.Frame(
            form_frame,
            bg="#999999",
            height=1
        )
        password_frame.pack(fill="x", pady=(8, 40))

        self.password_entry = tk.Entry(
            password_frame,
            font=("Arial", 12),
            bd=0,
            relief="flat",
            show="*",
            bg="white"
        )
        self.password_entry.pack(
            fill="x",
            ipady=7
        )

        # Login button
        login_button = tk.Button(
            form_frame,
            text="Login",
            font=("Arial", 12),
            bg="#101f55",
            fg="white",
            activebackground="#263b75",
            activeforeground="white",
            bd=0,
            cursor="hand2",
            command=self.login
        )
        login_button.pack(
            fill="x",
            ipady=12,
            pady=(0, 15)
        )

        # Enter key login
        self.password_entry.bind(
            "<Return>",
            lambda event: self.login()
        )

        self.username_entry.focus()

    def login(self):

        username = self.username_entry.get()
        password = self.password_entry.get()

        try:

            result = AuthService.login(
                username,
                password
            )

            if result:

                messagebox.showinfo(
                    "Success",
                    "Login successful!"
                )

                self.on_login_success()

            else:

                messagebox.showerror(
                    "Login Failed",
                    "Invalid username or password"
                )

                self.password_entry.delete(
                    0,
                    tk.END
                )

        except Exception as e:

            messagebox.showerror(
                "Login Error",
                str(e)
            )
