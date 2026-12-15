
import tkinter as tk
from tkinter import ttk, messagebox

from model.author import Author
from service.author_service import AuthorService


class AuthorView(tk.Frame):

    def __init__(self, parent, on_back=None):

        super().__init__(parent, bg="#F4F6F9")

        self.on_back = on_back

        self.create_widgets()
        self.load_authors()

    # =================================
    # CREATE USER INTERFACE
    # =================================

    def create_widgets(self):

        # Back button
        back_button = tk.Button(
            self,
            text="← Back to Dashboard",
            font=("Arial", 10, "bold"),
            bg="#172B4D",
            fg="white",
            activebackground="#29466F",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=self.go_back
        )

        back_button.pack(
            anchor="w",
            padx=20,
            pady=(12, 5)
        )

        # Heading
        heading = tk.Label(
            self,
            text="Author Management",
            font=("Arial", 20, "bold"),
            bg="#F4F6F9",
            fg="#172B4D"
        )

        heading.pack(
            anchor="w",
            padx=20,
            pady=8
        )

        # =================================
        # AUTHOR FORM
        # =================================

        form_frame = tk.LabelFrame(
            self,
            text="Author Details",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#172B4D",
            padx=15,
            pady=10
        )

        form_frame.pack(
            fill="x",
            padx=20,
            pady=8
        )

        # Author Name
        tk.Label(
            form_frame,
            text="Author Name:",
            font=("Arial", 10),
            bg="white"
        ).grid(row=0, column=0, padx=10, pady=8, sticky="w")

        self.name_entry = tk.Entry(
            form_frame,
            font=("Arial", 10),
            width=30
        )

        self.name_entry.grid(
            row=0,
            column=1,
            padx=10,
            pady=8
        )

        # Country
        tk.Label(
            form_frame,
            text="Country:",
            font=("Arial", 10),
            bg="white"
        ).grid(row=0, column=2, padx=10, pady=8, sticky="w")

        self.country_entry = tk.Entry(
            form_frame,
            font=("Arial", 10),
            width=25
        )

        self.country_entry.grid(
            row=0,
            column=3,
            padx=10,
            pady=8
        )

        # =================================
        # BUTTONS
        # =================================

        button_frame = tk.Frame(
            self,
            bg="#F4F6F9"
        )

        button_frame.pack(
            fill="x",
            padx=20,
            pady=8
        )

        self.create_button(
            button_frame, "Add Author",
            "#2874A6", self.add_author
        )

        self.create_button(
            button_frame, "Update",
            "#239B56", self.update_author
        )

        self.create_button(
            button_frame, "Delete",
            "#C0392B", self.delete_author
        )

        self.create_button(
            button_frame, "Clear",
            "#7F8C8D", self.clear_form
        )

        # =================================
        # SEARCH
        # =================================

        search_frame = tk.Frame(
            self,
            bg="#F4F6F9"
        )

        search_frame.pack(
            fill="x",
            padx=20,
            pady=8
        )

        tk.Label(
            search_frame,
            text="Search Author:",
            font=("Arial", 10, "bold"),
            bg="#F4F6F9"
        ).pack(side="left", padx=5)

        self.search_entry = tk.Entry(
            search_frame,
            font=("Arial", 10),
            width=30
        )

        self.search_entry.pack(
            side="left",
            padx=8
        )

        tk.Button(
            search_frame,
            text="Search",
            font=("Arial", 9, "bold"),
            bg="#2874A6",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.search_author
        ).pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Show All",
            font=("Arial", 9, "bold"),
            bg="#239B56",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.load_authors
        ).pack(side="left", padx=5)

        # =================================
        # AUTHOR TABLE
        # =================================

        table_frame = tk.Frame(
            self,
            bg="white"
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(5, 15)
        )

        columns = (
            "author_id",
            "author_name",
            "country"
        )

        self.author_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        self.author_table.heading(
            "author_id",
            text="Author ID"
        )

        self.author_table.heading(
            "author_name",
            text="Author Name"
        )

        self.author_table.heading(
            "country",
            text="Country"
        )

        self.author_table.column(
            "author_id",
            width=100,
            anchor="center"
        )

        self.author_table.column(
            "author_name",
            width=300
        )

        self.author_table.column(
            "country",
            width=200
        )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.author_table.yview
        )

        self.author_table.configure(
            yscrollcommand=scrollbar.set
        )

        self.author_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.author_table.bind(
            "<<TreeviewSelect>>",
            self.select_author
        )

    # =================================
    # BUTTON DESIGN
    # =================================

    def create_button(self, parent, text, color, command):

        button = tk.Button(
            parent,
            text=text,
            font=("Arial", 9, "bold"),
            bg=color,
            fg="white",
            activebackground=color,
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=command
        )

        button.pack(
            side="left",
            padx=5,
            ipadx=10,
            ipady=6
        )

    # =================================
    # GET AUTHOR DATA
    # =================================

    def get_author_data(self):

        author_name = self.name_entry.get().strip()
        country = self.country_entry.get().strip()

        author = Author(
            author_name=author_name,
            country=country
        )

        return author

    # =================================
    # ADD AUTHOR
    # =================================

    def add_author(self):

        try:

            author = self.get_author_data()

            author_id = AuthorService.add_author(author)

            messagebox.showinfo(
                "Success",
                f"Author added successfully!\nAuthor ID: {author_id}"
            )

            self.clear_form()
            self.load_authors()

        except ValueError as e:

            messagebox.showwarning(
                "Validation Error",
                str(e)
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # =================================
    # LOAD AUTHORS
    # =================================

    def load_authors(self):

        try:

            for row in self.author_table.get_children():
                self.author_table.delete(row)

            authors = AuthorService.get_all_authors()

            for author in authors:

                self.author_table.insert(
                    "",
                    "end",
                    values=(
                        author.author_id,
                        author.author_name,
                        author.country
                    )
                )

        except Exception as e:

            messagebox.showerror(
                "Error",
                f"Unable to load authors: {e}"
            )

    # =================================
    # SELECT AUTHOR
    # =================================

    def select_author(self, event):

        selected_item = self.author_table.selection()

        if not selected_item:
            return

        values = self.author_table.item(
            selected_item[0],
            "values"
        )

        self.clear_form()

        self.name_entry.insert(0, values[1])
        self.country_entry.insert(0, values[2])

    # =================================
    # UPDATE AUTHOR
    # =================================

    def update_author(self):

        selected_item = self.author_table.selection()

        if not selected_item:

            messagebox.showwarning(
                "Selection Required",
                "Please select an author to update."
            )
            return

        try:

            values = self.author_table.item(
                selected_item[0],
                "values"
            )

            author_id = int(values[0])

            author = self.get_author_data()
            author.author_id = author_id

            result = AuthorService.update_author(author)

            if result:

                messagebox.showinfo(
                    "Success",
                    "Author updated successfully!"
                )

                self.clear_form()
                self.load_authors()

            else:

                messagebox.showwarning(
                    "Not Found",
                    "Author was not updated."
                )

        except ValueError as e:

            messagebox.showwarning(
                "Validation Error",
                str(e)
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # =================================
    # DELETE AUTHOR
    # =================================

    def delete_author(self):

        selected_item = self.author_table.selection()

        if not selected_item:

            messagebox.showwarning(
                "Selection Required",
                "Please select an author to delete."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this author?"
        )

        if not confirm:
            return

        try:

            values = self.author_table.item(
                selected_item[0],
                "values"
            )

            author_id = int(values[0])

            result = AuthorService.delete_author(author_id)

            if result:

                messagebox.showinfo(
                    "Success",
                    "Author deleted successfully!"
                )

                self.clear_form()
                self.load_authors()

            else:

                messagebox.showwarning(
                    "Not Found",
                    "Author not found."
                )

        except Exception as e:

            messagebox.showerror(
                "Error",
                f"Unable to delete author: {e}"
            )

    # =================================
    # SEARCH AUTHOR
    # =================================

    def search_author(self):

        keyword = self.search_entry.get().strip()

        try:

            authors = AuthorService.search_authors(keyword)

            for row in self.author_table.get_children():
                self.author_table.delete(row)

            for author in authors:

                self.author_table.insert(
                    "",
                    "end",
                    values=(
                        author.author_id,
                        author.author_name,
                        author.country
                    )
                )

            if not authors:

                messagebox.showinfo(
                    "Search",
                    "No authors found."
                )

        except ValueError as e:

            messagebox.showwarning(
                "Validation Error",
                str(e)
            )

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # =================================
    # CLEAR FORM
    # =================================

    def clear_form(self):

        self.name_entry.delete(0, tk.END)
        self.country_entry.delete(0, tk.END)

        selected_item = self.author_table.selection()

        if selected_item:
            self.author_table.selection_remove(selected_item)

    # =================================
    # BACK TO DASHBOARD
    # =================================

    def go_back(self):

        if self.on_back:
            self.on_back()

