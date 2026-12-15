
import tkinter as tk
from tkinter import messagebox

from service.dashboard_service import DashboardService


class Dashboard(tk.Frame):

    def __init__(
        self,
        parent,
        on_open_books,
        on_open_authors,
        on_logout,
        on_open_categories,
        on_open_members,
        on_open_issues
    ):

        super().__init__(parent, bg="#F4F6F9")

        self.on_open_books = on_open_books
        self.on_open_authors = on_open_authors
        self.on_logout = on_logout
        self.on_open_categories = on_open_categories
        self.on_open_members = on_open_members
        self.on_open_issues = on_open_issues

        self.stat_labels = {}

        self.create_widgets()
        self.load_dashboard_stats()

    # ==================================
    # CREATE DASHBOARD
    # ==================================

    def create_widgets(self):

        # Sidebar
        self.sidebar = tk.Frame(
            self,
            bg="#172554",
            width=230
        )

        self.sidebar.pack(
            side="left",
            fill="y"
        )

        self.sidebar.pack_propagate(False)

        # Sidebar title
        tk.Label(
            self.sidebar,
            text="BOOK MANAGEMENT",
            font=("Arial", 13, "bold"),
            bg="#172554",
            fg="white"
        ).pack(pady=30)

        # Navigation buttons
        self.create_sidebar_button(
            "Dashboard",
            self.refresh_dashboard
        )

        self.create_sidebar_button(
            "Book Management",
            self.on_open_books
        )

        self.create_sidebar_button(
            "Author Management",
            self.on_open_authors
        )

        self.create_sidebar_button(
            "Category Management",
            self.on_open_categories
        )

        self.create_sidebar_button(
            "Member Management",
            self.on_open_members
        )

        self.create_sidebar_button(
            "Issue / Return Management",
            self.on_open_issues
        )

        # Logout button
        tk.Button(
            self.sidebar,
            text="Logout",
            font=("Arial", 11, "bold"),
            bg="#DC2626",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.logout
        ).pack(
            fill="x",
            padx=15,
            pady=(35, 10)
        )

        # Main content
        self.main_content = tk.Frame(
            self,
            bg="#F4F6F9"
        )

        self.main_content.pack(
            side="left",
            fill="both",
            expand=True
        )

        # Header
        header = tk.Frame(
            self.main_content,
            bg="#F4F6F9"
        )

        header.pack(
            fill="x",
            padx=30,
            pady=25
        )

        tk.Label(
            header,
            text="Dashboard",
            font=("Arial", 25, "bold"),
            bg="#F4F6F9",
            fg="#1E293B"
        ).pack(side="left")

        tk.Button(
            header,
            text="Refresh",
            font=("Arial", 10, "bold"),
            bg="#2563EB",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.refresh_dashboard
        ).pack(side="right")

        # Statistics section
        stats_frame = tk.Frame(
            self.main_content,
            bg="#F4F6F9"
        )

        stats_frame.pack(
            fill="x",
            padx=20,
            pady=10
        )

        # First row
        first_row = tk.Frame(
            stats_frame,
            bg="#F4F6F9"
        )

        first_row.pack(fill="x", pady=8)

        self.create_card(
            first_row,
            "Total Books",
            "total_books",
            "#2563EB"
        )

        self.create_card(
            first_row,
            "Total Members",
            "total_members",
            "#0891B2"
        )

        self.create_card(
            first_row,
            "Issued Books",
            "issued_books",
            "#D97706"
        )

        self.create_card(
            first_row,
            "Returned Books",
            "returned_books",
            "#16A34A"
        )

        # Second row
        second_row = tk.Frame(
            stats_frame,
            bg="#F4F6F9"
        )

        second_row.pack(fill="x", pady=8)

        self.create_card(
            second_row,
            "Overdue Books",
            "overdue_books",
            "#DC2626"
        )

        self.create_card(
            second_row,
            "Available Stock",
            "available_stock",
            "#7C3AED"
        )

        self.create_card(
            second_row,
            "Total Authors",
            "total_authors",
            "#475569"
        )

        self.create_card(
            second_row,
            "Total Categories",
            "total_categories",
            "#DB2777"
        )

        # Welcome section
        welcome_frame = tk.Frame(
            self.main_content,
            bg="white",
            highlightbackground="#E2E8F0",
            highlightthickness=1
        )

        welcome_frame.pack(
            fill="x",
            padx=30,
            pady=25
        )

        tk.Label(
            welcome_frame,
            text="Welcome to Book Management System",
            font=("Arial", 18, "bold"),
            bg="white",
            fg="#1E293B"
        ).pack(
            anchor="w",
            padx=25,
            pady=(20, 8)
        )

        tk.Label(
            welcome_frame,
            text=(
                "Manage books, authors, categories, members, "
                "and book issue and return records from one place."
            ),
            font=("Arial", 11),
            bg="white",
            fg="#64748B",
            wraplength=750,
            justify="left"
        ).pack(
            anchor="w",
            padx=25,
            pady=(0, 15)
        )

        tk.Button(
            welcome_frame,
            text="Open Book Management",
            font=("Arial", 10, "bold"),
            bg="#2563EB",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.on_open_books
        ).pack(
            anchor="w",
            padx=25,
            pady=(0, 20)
        )

    # ==================================
    # SIDEBAR BUTTON
    # ==================================

    def create_sidebar_button(self, text, command):

        tk.Button(
            self.sidebar,
            text=text,
            font=("Arial", 10),
            bg="#172554",
            fg="white",
            activebackground="#1E40AF",
            activeforeground="white",
            relief="flat",
            anchor="w",
            padx=18,
            cursor="hand2",
            command=command
        ).pack(
            fill="x",
            padx=8,
            pady=4
        )

    # ==================================
    # DASHBOARD STATISTIC CARD
    # ==================================

    def create_card(self, parent, title, key, color):

        card = tk.Frame(
            parent,
            bg="white",
            highlightbackground="#E2E8F0",
            highlightthickness=1
        )

        card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=8,
            ipady=10
        )

        tk.Frame(
            card,
            bg=color,
            height=5
        ).pack(fill="x")

        tk.Label(
            card,
            text=title,
            font=("Arial", 10, "bold"),
            bg="white",
            fg="#64748B"
        ).pack(
            anchor="w",
            padx=15,
            pady=(15, 5)
        )

        value_label = tk.Label(
            card,
            text="0",
            font=("Arial", 25, "bold"),
            bg="white",
            fg=color
        )

        value_label.pack(
            anchor="w",
            padx=15,
            pady=(0, 12)
        )

        self.stat_labels[key] = value_label

    # ==================================
    # LOAD DASHBOARD STATISTICS
    # ==================================

    def load_dashboard_stats(self):

        try:

            stats = DashboardService.get_dashboard_stats()

            for key, label in self.stat_labels.items():

                value = stats.get(key, 0)

                label.config(text=str(value or 0))

        except Exception as e:

            messagebox.showerror(
                "Dashboard Error",
                str(e)
            )

    # ==================================
    # REFRESH DASHBOARD
    # ==================================

    def refresh_dashboard(self):

        self.load_dashboard_stats()

    # ==================================
    # LOGOUT
    # ==================================

    def logout(self):

        confirm = messagebox.askyesno(
            "Logout",
            "Are you sure you want to logout?"
        )

        if confirm:
            self.on_logout()


