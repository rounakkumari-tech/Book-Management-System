
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date

from model.book_issue import BookIssue
from service.issue_service import IssueService
from service.book_service import BookService
from service.member_service import MemberService


class IssueView(tk.Frame):

    def __init__(self, parent, on_back=None):

        super().__init__(parent, bg="#F4F6F9")

        self.on_back = on_back

        self.create_widgets()
        self.load_dropdowns()
        self.load_issues()

    # ==============================
    # CREATE UI
    # ==============================

    def create_widgets(self):

        # Header
        header = tk.Frame(self, bg="#F4F6F9")
        header.pack(fill="x", padx=25, pady=15)

        tk.Button(
            header,
            text="← Back to Dashboard",
            bg="#E2E8F0",
            fg="#1E293B",
            relief="flat",
            command=self.go_back
        ).pack(side="left")

        tk.Label(
            header,
            text="Book Issue & Return Management",
            font=("Arial", 21, "bold"),
            bg="#F4F6F9",
            fg="#1E293B"
        ).pack(side="left", padx=20)

        # Issue Form
        form = tk.LabelFrame(
            self,
            text="Issue a Book",
            font=("Arial", 12, "bold"),
            bg="white",
            padx=15,
            pady=12
        )

        form.pack(fill="x", padx=25, pady=10)

        # Book Dropdown
        tk.Label(
            form,
            text="Select Book",
            bg="white"
        ).grid(row=0, column=0, padx=10, pady=8, sticky="w")

        self.book_combo = ttk.Combobox(
            form,
            width=30,
            state="readonly"
        )

        self.book_combo.grid(row=0, column=1, padx=10, pady=8)

        # Member Dropdown
        tk.Label(
            form,
            text="Select Member",
            bg="white"
        ).grid(row=0, column=2, padx=10, pady=8, sticky="w")

        self.member_combo = ttk.Combobox(
            form,
            width=30,
            state="readonly"
        )

        self.member_combo.grid(row=0, column=3, padx=10, pady=8)

        # Issue Date
        tk.Label(
            form,
            text="Issue Date (YYYY-MM-DD)",
            bg="white"
        ).grid(row=1, column=0, padx=10, pady=8, sticky="w")

        self.issue_date_entry = tk.Entry(
            form,
            width=33
        )

        self.issue_date_entry.grid(row=1, column=1, padx=10, pady=8)

        # Due Date
        tk.Label(
            form,
            text="Due Date (YYYY-MM-DD)",
            bg="white"
        ).grid(row=1, column=2, padx=10, pady=8, sticky="w")

        self.due_date_entry = tk.Entry(
            form,
            width=33
        )

        self.due_date_entry.grid(row=1, column=3, padx=10, pady=8)

        # Issue Button
        tk.Button(
            form,
            text="Issue Book",
            bg="#2563EB",
            fg="white",
            width=18,
            relief="flat",
            command=self.issue_book
        ).grid(
            row=2,
            column=0,
            columnspan=4,
            pady=12
        )

        # Search Section
        search_frame = tk.Frame(self, bg="#F4F6F9")
        search_frame.pack(fill="x", padx=25, pady=10)

        tk.Label(
            search_frame,
            text="Search Issue:",
            bg="#F4F6F9",
            font=("Arial", 10, "bold")
        ).pack(side="left", padx=5)

        self.search_entry = tk.Entry(
            search_frame,
            width=30
        )

        self.search_entry.pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Search",
            bg="#2563EB",
            fg="white",
            relief="flat",
            command=self.search_issues
        ).pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Show All",
            bg="#475569",
            fg="white",
            relief="flat",
            command=self.load_issues
        ).pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Return Selected Book",
            bg="#16A34A",
            fg="white",
            relief="flat",
            command=self.return_book
        ).pack(side="left", padx=10)

        # Issue Records Table
        table_frame = tk.Frame(self, bg="white")

        table_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=10
        )

        columns = (
            "issue_id",
            "book_id",
            "book_title",
            "member_id",
            "member_name",
            "issue_date",
            "due_date",
            "return_date",
            "status"
        )

        self.issue_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        headings = {
            "issue_id": "Issue ID",
            "book_id": "Book ID",
            "book_title": "Book Title",
            "member_id": "Member ID",
            "member_name": "Member Name",
            "issue_date": "Issue Date",
            "due_date": "Due Date",
            "return_date": "Return Date",
            "status": "Status"
        }

        widths = {
            "issue_id": 65,
            "book_id": 65,
            "book_title": 150,
            "member_id": 75,
            "member_name": 130,
            "issue_date": 100,
            "due_date": 100,
            "return_date": 100,
            "status": 90
        }

        for column in columns:

            self.issue_table.heading(
                column,
                text=headings[column]
            )

            self.issue_table.column(
                column,
                width=widths[column],
                anchor="center"
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.issue_table.yview
        )

        self.issue_table.configure(
            yscrollcommand=scrollbar.set
        )

        self.issue_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(side="right", fill="y")

    # ==============================
    # LOAD BOOKS AND MEMBERS
    # ==============================

    def load_dropdowns(self):

        try:

            books = BookService.get_all_books()
            members = MemberService.get_all_members()

            self.book_map = {}
            self.member_map = {}

            book_values = []

            for book in books:

                display = f"{book.book_id} - {book.title}"

                self.book_map[display] = book.book_id
                book_values.append(display)

            self.book_combo["values"] = book_values

            member_values = []

            for member in members:

                display = f"{member.member_id} - {member.member_name}"

                self.member_map[display] = member.member_id
                member_values.append(display)

            self.member_combo["values"] = member_values

        except Exception as e:

            messagebox.showerror(
                "Error",
                f"Unable to load dropdowns: {e}"
            )

    # ==============================
    # CLEAR ISSUE FORM
    # ==============================

    def clear_issue_form(self):

        # Clear book dropdown
        self.book_combo.set("")

        # Clear member dropdown
        self.member_combo.set("")

        # Completely clear issue date
        self.issue_date_entry.delete(0, tk.END)

        # Completely clear due date
        self.due_date_entry.delete(0, tk.END)

        # Remove any table selection
        self.issue_table.selection_remove(
            self.issue_table.selection()
        )

    # ==============================
    # ISSUE BOOK
    # ==============================

    def issue_book(self):

        try:

            selected_book = self.book_combo.get()
            selected_member = self.member_combo.get()

            if not selected_book or not selected_member:

                messagebox.showwarning(
                    "Warning",
                    "Please select both book and member"
                )

                return

            issue = BookIssue(
                book_id=self.book_map[selected_book],
                member_id=self.member_map[selected_member],
                issue_date=self.issue_date_entry.get().strip(),
                due_date=self.due_date_entry.get().strip()
            )

            issue_id = IssueService.issue_book(issue)

            # Clear the form after successful issue
            self.clear_issue_form()

            # Refresh issue records
            self.load_issues()

            # Refresh dropdowns
            self.load_dropdowns()

            messagebox.showinfo(
                "Success",
                f"Book issued successfully!\nIssue ID: {issue_id}"
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # ==============================
    # LOAD ISSUE RECORDS
    # ==============================

    def load_issues(self):

        try:

            issues = IssueService.get_all_issues()

            self.display_issues(issues)

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # ==============================
    # DISPLAY ISSUE RECORDS
    # ==============================

    def display_issues(self, issues):

        self.issue_table.delete(
            *self.issue_table.get_children()
        )

        for issue in issues:

            self.issue_table.insert(
                "",
                "end",
                values=(
                    issue["issue_id"],
                    issue["book_id"],
                    issue["book_title"],
                    issue["member_id"],
                    issue["member_name"],
                    issue["issue_date"],
                    issue["due_date"],
                    issue["return_date"] or "-",
                    issue["status"]
                )
            )

    # ==============================
    # SEARCH ISSUES
    # ==============================

    def search_issues(self):

        try:

            keyword = self.search_entry.get().strip()

            if not keyword:

                messagebox.showwarning(
                    "Warning",
                    "Please enter a search keyword"
                )

                return

            issues = IssueService.search_issues(keyword)

            self.display_issues(issues)

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # ==============================
    # RETURN BOOK
    # ==============================

    def return_book(self):

        selected = self.issue_table.selection()

        if not selected:

            messagebox.showwarning(
                "Warning",
                "Please select an issue record"
            )

            return

        values = self.issue_table.item(
            selected[0],
            "values"
        )

        issue_id = int(values[0])

        if values[8] == "Returned":

            messagebox.showwarning(
                "Warning",
                "This book has already been returned"
            )

            return

        confirm = messagebox.askyesno(
            "Confirm Return",
            "Are you sure you want to return this book?"
        )

        if not confirm:
            return

        try:

            IssueService.return_book(issue_id)

            self.load_issues()
            self.load_dropdowns()

            messagebox.showinfo(
                "Success",
                "Book returned successfully!"
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # ==============================
    # BACK TO DASHBOARD
    # ==============================

    def go_back(self):

        if self.on_back:
            self.on_back()


