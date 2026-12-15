
import tkinter as tk
from tkinter import ttk, messagebox

from model.book import Book
from service.book_service import BookService


class BookView(tk.Frame):

    def __init__(self, parent, on_back=None):

        super().__init__(parent, bg="#F4F6F9")

        self.on_back = on_back
        self.selected_book_id = None

        self.create_widgets()
        self.load_books()

    # ================= CREATE WIDGETS =================

    def create_widgets(self):

        # Top navigation
        top_frame = tk.Frame(self, bg="#F4F6F9")
        top_frame.pack(fill="x", padx=20, pady=10)

        tk.Button(
            top_frame,
            text="← Back to Dashboard",
            font=("Arial", 10, "bold"),
            bg="#E2E8F0",
            fg="#1E293B",
            relief="flat",
            cursor="hand2",
            command=self.go_back
        ).pack(side="left")

        # Heading
        tk.Label(
            self,
            text="Book Management",
            font=("Arial", 22, "bold"),
            bg="#F4F6F9",
            fg="#1E293B"
        ).pack(pady=10)

        # Main form
        form_frame = tk.LabelFrame(
            self,
            text="Book Details",
            font=("Arial", 11, "bold"),
            bg="white",
            padx=15,
            pady=15
        )

        form_frame.pack(fill="x", padx=20, pady=10)

        # Form fields
        self.title_entry = self.create_field(
            form_frame, "Book Title", 0, 0
        )

        self.isbn_entry = self.create_field(
            form_frame, "ISBN", 0, 2
        )

        self.author_entry = self.create_field(
            form_frame, "Author ID", 1, 0
        )

        self.category_entry = self.create_field(
            form_frame, "Category ID", 1, 2
        )

        self.price_entry = self.create_field(
            form_frame, "Price", 2, 0
        )

        self.quantity_entry = self.create_field(
            form_frame, "Quantity", 2, 2
        )

        # Buttons
        button_frame = tk.Frame(self, bg="#F4F6F9")
        button_frame.pack(fill="x", padx=20, pady=10)

        self.create_button(
            button_frame, "Add Book", "#2563EB",
            self.add_book
        ).pack(side="left", padx=5)

        self.create_button(
            button_frame, "Update Book", "#059669",
            self.update_book
        ).pack(side="left", padx=5)

        self.create_button(
            button_frame, "Delete Book", "#DC2626",
            self.delete_book
        ).pack(side="left", padx=5)

        self.create_button(
            button_frame, "Clear", "#64748B",
            self.clear_form
        ).pack(side="left", padx=5)

        # Search section
        search_frame = tk.Frame(self, bg="#F4F6F9")
        search_frame.pack(fill="x", padx=20, pady=10)

        tk.Label(
            search_frame,
            text="Search Book:",
            font=("Arial", 10, "bold"),
            bg="#F4F6F9"
        ).pack(side="left", padx=5)

        self.search_entry = tk.Entry(
            search_frame,
            font=("Arial", 11),
            width=30
        )
        self.search_entry.pack(side="left", padx=5)

        self.create_button(
            search_frame, "Search", "#2563EB",
            self.search_books
        ).pack(side="left", padx=5)

        self.create_button(
            search_frame, "Show All", "#475569",
            self.load_books
        ).pack(side="left", padx=5)

        # Book table
        table_frame = tk.Frame(self, bg="white")
        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        columns = (
            "book_id",
            "title",
            "isbn",
            "author_id",
            "category_id",
            "price",
            "quantity"
        )

        self.book_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        headings = {
            "book_id": "Book ID",
            "title": "Title",
            "isbn": "ISBN",
            "author_id": "Author ID",
            "category_id": "Category ID",
            "price": "Price",
            "quantity": "Quantity"
        }

        widths = {
            "book_id": 70,
            "title": 200,
            "isbn": 150,
            "author_id": 100,
            "category_id": 110,
            "price": 100,
            "quantity": 100
        }

        for column in columns:
            self.book_table.heading(
                column,
                text=headings[column]
            )

            self.book_table.column(
                column,
                width=widths[column],
                anchor="center"
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.book_table.yview
        )

        self.book_table.configure(
            yscrollcommand=scrollbar.set
        )

        self.book_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(side="right", fill="y")

        self.book_table.bind(
            "<<TreeviewSelect>>",
            self.select_book
        )

    # ================= HELPER METHODS =================

    def create_field(self, parent, label, row, column):

        frame = tk.Frame(parent, bg="white")
        frame.grid(
            row=row,
            column=column,
            padx=15,
            pady=8,
            sticky="w"
        )

        tk.Label(
            frame,
            text=label,
            font=("Arial", 10, "bold"),
            bg="white"
        ).pack(anchor="w")

        entry = tk.Entry(
            frame,
            font=("Arial", 11),
            width=28
        )

        entry.pack(pady=5)

        return entry

    def create_button(self, parent, text, color, command):

        return tk.Button(
            parent,
            text=text,
            font=("Arial", 10, "bold"),
            bg=color,
            fg="white",
            activebackground=color,
            activeforeground="white",
            relief="flat",
            padx=12,
            pady=7,
            cursor="hand2",
            command=command
        )

    def get_book_data(self):

        title = self.title_entry.get().strip()
        isbn = self.isbn_entry.get().strip()
        author_id = int(self.author_entry.get())
        category_id = int(self.category_entry.get())
        price = float(self.price_entry.get())
        quantity = int(self.quantity_entry.get())

        return Book(
            book_id=self.selected_book_id,
            title=title,
            isbn=isbn,
            author_id=author_id,
            category_id=category_id,
            price=price,
            quantity=quantity
        )

    def get_value(self, book, field):

        if isinstance(book, dict):
            return book.get(field)

        return getattr(book, field, None)

    # ================= BACK TO DASHBOARD =================

    def go_back(self):

        if self.on_back:
            self.on_back()

    # ================= ADD BOOK =================

    def add_book(self):

        try:

            book = self.get_book_data()

            result = BookService.add_book(book)

            if result:
                messagebox.showinfo(
                    "Success",
                    "Book added successfully!"
                )

                self.clear_form()
                self.load_books()

        except ValueError as e:
            messagebox.showerror("Validation Error", str(e))

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ================= LOAD BOOKS =================

    def load_books(self):

        try:

            for row in self.book_table.get_children():
                self.book_table.delete(row)

            books = BookService.get_all_books()

            for book in books:

                self.book_table.insert(
                    "",
                    "end",
                    values=(
                        self.get_value(book, "book_id"),
                        self.get_value(book, "title"),
                        self.get_value(book, "isbn"),
                        self.get_value(book, "author_id"),
                        self.get_value(book, "category_id"),
                        self.get_value(book, "price"),
                        self.get_value(book, "quantity")
                    )
                )

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ================= SELECT BOOK =================

    def select_book(self, event):

        selected = self.book_table.selection()

        if not selected:
            return

        values = self.book_table.item(
            selected[0],
            "values"
        )

        self.selected_book_id = int(values[0])

        self.clear_entries_only()

        self.title_entry.insert(0, values[1])
        self.isbn_entry.insert(0, values[2])
        self.author_entry.insert(0, values[3])
        self.category_entry.insert(0, values[4])
        self.price_entry.insert(0, values[5])
        self.quantity_entry.insert(0, values[6])

    # ================= UPDATE BOOK =================

    def update_book(self):

        try:

            if self.selected_book_id is None:
                messagebox.showwarning(
                    "Warning",
                    "Please select a book first."
                )
                return

            book = self.get_book_data()

            result = BookService.update_book(book)

            if result:
                messagebox.showinfo(
                    "Success",
                    "Book updated successfully!"
                )

                self.clear_form()
                self.load_books()

        except ValueError as e:
            messagebox.showerror("Validation Error", str(e))

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ================= DELETE BOOK =================

    def delete_book(self):

        try:

            if self.selected_book_id is None:
                messagebox.showwarning(
                    "Warning",
                    "Please select a book first."
                )
                return

            confirm = messagebox.askyesno(
                "Confirm Delete",
                "Are you sure you want to delete this book?"
            )

            if not confirm:
                return

            BookService.delete_book(self.selected_book_id)

            messagebox.showinfo(
                "Success",
                "Book deleted successfully!"
            )

            self.clear_form()
            self.load_books()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ================= SEARCH BOOKS =================

    def search_books(self):

        try:

            keyword = self.search_entry.get().strip()

            if not keyword:
                messagebox.showwarning(
                    "Warning",
                    "Please enter a search keyword."
                )
                return

            books = BookService.search_books(keyword)

            for row in self.book_table.get_children():
                self.book_table.delete(row)

            for book in books:

                self.book_table.insert(
                    "",
                    "end",
                    values=(
                        self.get_value(book, "book_id"),
                        self.get_value(book, "title"),
                        self.get_value(book, "isbn"),
                        self.get_value(book, "author_id"),
                        self.get_value(book, "category_id"),
                        self.get_value(book, "price"),
                        self.get_value(book, "quantity")
                    )
                )

        except Exception as e:
            messagebox.showerror("Error", str(e))

    # ================= CLEAR FORM =================

    def clear_entries_only(self):

        self.title_entry.delete(0, tk.END)
        self.isbn_entry.delete(0, tk.END)
        self.author_entry.delete(0, tk.END)
        self.category_entry.delete(0, tk.END)
        self.price_entry.delete(0, tk.END)
        self.quantity_entry.delete(0, tk.END)

    def clear_form(self):

        self.selected_book_id = None

        self.clear_entries_only()

        self.search_entry.delete(0, tk.END)

        for item in self.book_table.selection():
            self.book_table.selection_remove(item)

