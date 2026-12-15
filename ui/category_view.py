
import tkinter as tk
from tkinter import ttk, messagebox

from model.category import Category
from service.category_service import CategoryService


class CategoryView(tk.Frame):

    def __init__(self, parent, on_back=None):

        super().__init__(parent, bg="#F4F6F9")

        self.on_back = on_back

        self.create_widgets()
        self.load_categories()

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
            text="Category Management",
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
        # CATEGORY FORM
        # =================================

        form_frame = tk.LabelFrame(
            self,
            text="Category Details",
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

        tk.Label(
            form_frame,
            text="Category Name:",
            font=("Arial", 10),
            bg="white"
        ).grid(
            row=0,
            column=0,
            padx=10,
            pady=8,
            sticky="w"
        )

        self.category_entry = tk.Entry(
            form_frame,
            font=("Arial", 10),
            width=40
        )

        self.category_entry.grid(
            row=0,
            column=1,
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
            button_frame,
            "Add Category",
            "#2874A6",
            self.add_category
        )

        self.create_button(
            button_frame,
            "Update",
            "#239B56",
            self.update_category
        )

        self.create_button(
            button_frame,
            "Delete",
            "#C0392B",
            self.delete_category
        )

        self.create_button(
            button_frame,
            "Clear",
            "#7F8C8D",
            self.clear_form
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
            text="Search Category:",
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
            command=self.search_category
        ).pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Show All",
            font=("Arial", 9, "bold"),
            bg="#239B56",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=self.load_categories
        ).pack(side="left", padx=5)

        # =================================
        # CATEGORY TABLE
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
            "category_id",
            "category_name"
        )

        self.category_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        self.category_table.heading(
            "category_id",
            text="Category ID"
        )

        self.category_table.heading(
            "category_name",
            text="Category Name"
        )

        self.category_table.column(
            "category_id",
            width=120,
            anchor="center"
        )

        self.category_table.column(
            "category_name",
            width=350
        )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.category_table.yview
        )

        self.category_table.configure(
            yscrollcommand=scrollbar.set
        )

        self.category_table.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.category_table.bind(
            "<<TreeviewSelect>>",
            self.select_category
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
    # ADD CATEGORY
    # =================================

    def add_category(self):

        try:

            category_name = self.category_entry.get().strip()

            category = Category(
                category_name=category_name
            )

            category_id = CategoryService.add_category(category)

            messagebox.showinfo(
                "Success",
                f"Category added successfully!\nCategory ID: {category_id}"
            )

            self.clear_form()
            self.load_categories()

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
    # LOAD CATEGORIES
    # =================================

    def load_categories(self):

        try:

            for row in self.category_table.get_children():
                self.category_table.delete(row)

            categories = CategoryService.get_all_categories()

            for category in categories:

                self.category_table.insert(
                    "",
                    "end",
                    values=(
                        category.category_id,
                        category.category_name
                    )
                )

        except Exception as e:

            messagebox.showerror(
                "Error",
                f"Unable to load categories: {e}"
            )

    # =================================
    # SELECT CATEGORY
    # =================================

    def select_category(self, event):

        selected_item = self.category_table.selection()

        if not selected_item:
            return

        values = self.category_table.item(
            selected_item[0],
            "values"
        )

        self.category_entry.delete(0, tk.END)

        self.category_entry.insert(
            0,
            values[1]
        )

    # =================================
    # UPDATE CATEGORY
    # =================================

    def update_category(self):

        selected_item = self.category_table.selection()

        if not selected_item:

            messagebox.showwarning(
                "Selection Required",
                "Please select a category to update."
            )

            return

        try:

            values = self.category_table.item(
                selected_item[0],
                "values"
            )

            category_id = int(values[0])

            category = Category(
                category_id=category_id,
                category_name=self.category_entry.get().strip()
            )

            result = CategoryService.update_category(category)

            if result:

                messagebox.showinfo(
                    "Success",
                    "Category updated successfully!"
                )

                self.clear_form()
                self.load_categories()

            else:

                messagebox.showwarning(
                    "Not Found",
                    "Category was not updated."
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
    # DELETE CATEGORY
    # =================================

    def delete_category(self):

        selected_item = self.category_table.selection()

        if not selected_item:

            messagebox.showwarning(
                "Selection Required",
                "Please select a category to delete."
            )

            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this category?"
        )

        if not confirm:
            return

        try:

            values = self.category_table.item(
                selected_item[0],
                "values"
            )

            category_id = int(values[0])

            result = CategoryService.delete_category(category_id)

            if result:

                messagebox.showinfo(
                    "Success",
                    "Category deleted successfully!"
                )

                self.clear_form()
                self.load_categories()

            else:

                messagebox.showwarning(
                    "Not Found",
                    "Category not found."
                )

        except Exception as e:

            messagebox.showerror(
                "Error",
                f"Unable to delete category: {e}"
            )

    # =================================
    # SEARCH CATEGORY
    # =================================

    def search_category(self):

        keyword = self.search_entry.get().strip()

        try:

            categories = CategoryService.search_categories(keyword)

            for row in self.category_table.get_children():
                self.category_table.delete(row)

            for category in categories:

                self.category_table.insert(
                    "",
                    "end",
                    values=(
                        category.category_id,
                        category.category_name
                    )
                )

            if not categories:

                messagebox.showinfo(
                    "Search",
                    "No categories found."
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

        self.category_entry.delete(0, tk.END)

        selected_item = self.category_table.selection()

        if selected_item:
            self.category_table.selection_remove(selected_item)

    # =================================
    # BACK TO DASHBOARD
    # =================================

    def go_back(self):

        if self.on_back:
            self.on_back()
