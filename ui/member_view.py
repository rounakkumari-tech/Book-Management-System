
import tkinter as tk
from tkinter import ttk, messagebox

from model.member import Member
from service.member_service import MemberService


class MemberView(tk.Frame):

    def __init__(self, parent, on_back=None):

        super().__init__(parent, bg="#F4F6F9")

        self.on_back = on_back
        self.selected_member_id = None

        self.create_widgets()
        self.load_members()

    def create_widgets(self):

        # Header
        header = tk.Frame(self, bg="#F4F6F9")
        header.pack(fill="x", padx=25, pady=20)

        tk.Button(
            header,
            text="← Back to Dashboard",
            font=("Arial", 10),
            bg="#E2E8F0",
            fg="#1E293B",
            relief="flat",
            cursor="hand2",
            command=self.go_back
        ).pack(side="left")

        tk.Label(
            header,
            text="Member Management",
            font=("Arial", 22, "bold"),
            bg="#F4F6F9",
            fg="#1E293B"
        ).pack(side="left", padx=25)

        # Main content
        content = tk.Frame(self, bg="#F4F6F9")
        content.pack(fill="both", expand=True, padx=25, pady=10)

        # Member form
        form = tk.LabelFrame(
            content,
            text="Member Details",
            font=("Arial", 12, "bold"),
            bg="white",
            fg="#1E293B",
            padx=20,
            pady=15
        )

        form.pack(fill="x", pady=10)

        # Member name
        tk.Label(
            form,
            text="Member Name",
            bg="white",
            font=("Arial", 10)
        ).grid(row=0, column=0, sticky="w", padx=10, pady=8)

        self.name_entry = tk.Entry(
            form,
            font=("Arial", 11),
            width=30
        )
        self.name_entry.grid(row=0, column=1, padx=10, pady=8)

        # Email
        tk.Label(
            form,
            text="Email",
            bg="white",
            font=("Arial", 10)
        ).grid(row=0, column=2, sticky="w", padx=10, pady=8)

        self.email_entry = tk.Entry(
            form,
            font=("Arial", 11),
            width=30
        )
        self.email_entry.grid(row=0, column=3, padx=10, pady=8)

        # Phone
        tk.Label(
            form,
            text="Phone",
            bg="white",
            font=("Arial", 10)
        ).grid(row=1, column=0, sticky="w", padx=10, pady=8)

        self.phone_entry = tk.Entry(
            form,
            font=("Arial", 11),
            width=30
        )
        self.phone_entry.grid(row=1, column=1, padx=10, pady=8)

        # Buttons
        button_frame = tk.Frame(form, bg="white")
        button_frame.grid(
            row=2,
            column=0,
            columnspan=4,
            pady=15
        )

        tk.Button(
            button_frame,
            text="Add Member",
            bg="#2563EB",
            fg="white",
            width=13,
            relief="flat",
            command=self.add_member
        ).pack(side="left", padx=5)

        tk.Button(
            button_frame,
            text="Update",
            bg="#16A34A",
            fg="white",
            width=13,
            relief="flat",
            command=self.update_member
        ).pack(side="left", padx=5)

        tk.Button(
            button_frame,
            text="Delete",
            bg="#DC2626",
            fg="white",
            width=13,
            relief="flat",
            command=self.delete_member
        ).pack(side="left", padx=5)

        tk.Button(
            button_frame,
            text="Clear",
            bg="#64748B",
            fg="white",
            width=13,
            relief="flat",
            command=self.clear_fields
        ).pack(side="left", padx=5)

        # Search section
        search_frame = tk.Frame(content, bg="#F4F6F9")
        search_frame.pack(fill="x", pady=10)

        tk.Label(
            search_frame,
            text="Search Member:",
            font=("Arial", 11, "bold"),
            bg="#F4F6F9"
        ).pack(side="left", padx=5)

        self.search_entry = tk.Entry(
            search_frame,
            font=("Arial", 11),
            width=30
        )
        self.search_entry.pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Search",
            bg="#2563EB",
            fg="white",
            width=10,
            relief="flat",
            command=self.search_members
        ).pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Show All",
            bg="#475569",
            fg="white",
            width=10,
            relief="flat",
            command=self.load_members
        ).pack(side="left", padx=5)

        # Table
        table_frame = tk.Frame(content, bg="white")
        table_frame.pack(fill="both", expand=True, pady=10)

        columns = (
            "member_id",
            "member_name",
            "email",
            "phone",
            "registration_date"
        )

        self.member_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        self.member_table.heading("member_id", text="Member ID")
        self.member_table.heading("member_name", text="Member Name")
        self.member_table.heading("email", text="Email")
        self.member_table.heading("phone", text="Phone")
        self.member_table.heading(
            "registration_date",
            text="Registration Date"
        )

        self.member_table.column("member_id", width=80, anchor="center")
        self.member_table.column("member_name", width=180)
        self.member_table.column("email", width=220)
        self.member_table.column("phone", width=130)
        self.member_table.column(
            "registration_date",
            width=150,
            anchor="center"
        )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.member_table.yview
        )

        self.member_table.configure(yscrollcommand=scrollbar.set)

        self.member_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(side="right", fill="y")

        self.member_table.bind(
            "<<TreeviewSelect>>",
            self.select_member
        )

    # Get form data
    def get_member_data(self):

        return Member(
            member_id=self.selected_member_id,
            member_name=self.name_entry.get(),
            email=self.email_entry.get(),
            phone=self.phone_entry.get()
        )

    # Add member
    def add_member(self):

        try:

            member = self.get_member_data()

            member_id = MemberService.add_member(member)

            messagebox.showinfo(
                "Success",
                f"Member added successfully!\nMember ID: {member_id}"
            )

            self.clear_fields()
            self.load_members()

        except Exception as e:

            messagebox.showerror("Error", str(e))

    # Load all members
    def load_members(self):

        try:

            members = MemberService.get_all_members()

            self.member_table.delete(
                *self.member_table.get_children()
            )

            for member in members:

                self.member_table.insert(
                    "",
                    "end",
                    values=(
                        member.member_id,
                        member.member_name,
                        member.email,
                        member.phone,
                        member.registration_date
                    )
                )

        except Exception as e:

            messagebox.showerror("Error", str(e))

    # Select member
    def select_member(self, event):

        selected = self.member_table.selection()

        if not selected:
            return

        values = self.member_table.item(
            selected[0],
            "values"
        )

        self.selected_member_id = int(values[0])

        self.clear_entry_fields()

        self.name_entry.insert(0, values[1])
        self.email_entry.insert(0, values[2])
        self.phone_entry.insert(0, values[3])

    # Update member
    def update_member(self):

        try:

            if not self.selected_member_id:
                messagebox.showwarning(
                    "Warning",
                    "Please select a member first"
                )
                return

            member = self.get_member_data()

            result = MemberService.update_member(member)

            if result:

                messagebox.showinfo(
                    "Success",
                    "Member updated successfully!"
                )

            else:

                messagebox.showwarning(
                    "Warning",
                    "No member was updated"
                )

            self.clear_fields()
            self.load_members()

        except Exception as e:

            messagebox.showerror("Error", str(e))

    # Delete member
    def delete_member(self):

        try:

            if not self.selected_member_id:
                messagebox.showwarning(
                    "Warning",
                    "Please select a member first"
                )
                return

            confirm = messagebox.askyesno(
                "Confirm Delete",
                "Are you sure you want to delete this member?"
            )

            if not confirm:
                return

            result = MemberService.delete_member(
                self.selected_member_id
            )

            if result:

                messagebox.showinfo(
                    "Success",
                    "Member deleted successfully!"
                )

            else:

                messagebox.showwarning(
                    "Warning",
                    "Member not found"
                )

            self.clear_fields()
            self.load_members()

        except Exception as e:

            messagebox.showerror("Error", str(e))

    # Search members
    def search_members(self):

        try:

            keyword = self.search_entry.get().strip()

            members = MemberService.search_members(keyword)

            self.member_table.delete(
                *self.member_table.get_children()
            )

            for member in members:

                self.member_table.insert(
                    "",
                    "end",
                    values=(
                        member.member_id,
                        member.member_name,
                        member.email,
                        member.phone,
                        member.registration_date
                    )
                )

        except Exception as e:

            messagebox.showerror("Error", str(e))

    # Clear entry fields
    def clear_entry_fields(self):

        self.name_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.phone_entry.delete(0, tk.END)

    # Clear everything
    def clear_fields(self):

        self.selected_member_id = None

        self.clear_entry_fields()

        self.search_entry.delete(0, tk.END)

        for item in self.member_table.selection():
            self.member_table.selection_remove(item)

    # Back to dashboard
    def go_back(self):

        if self.on_back:
            self.on_back()
