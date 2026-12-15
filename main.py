
import tkinter as tk


from ui.login_view import LoginView
from ui.dashboard import Dashboard
from ui.book_view import BookView
from ui.author_view import AuthorView
from ui.category_view import CategoryView
from ui.member_view import MemberView
from ui.issue_view import IssueView


class BookManagementApp:

    def __init__(self, root):

        self.root = root

        self.show_login()

    def clear_screen(self):

        for widget in self.root.winfo_children():
            widget.destroy()

    def show_login(self):

        self.clear_screen()

        LoginView(
            self.root,
            self.show_dashboard
        )

    def show_dashboard(self):

        self.clear_screen()

        dashboard = Dashboard(
            self.root,
            self.show_books,
            self.show_authors,
            self.show_login,
            self.show_categories,
            self.show_members,
            self.show_issues
        )

        dashboard.pack(
            fill="both",
            expand=True
        )

    def show_books(self):

        self.clear_screen()

        book_view = BookView(self.root,on_back=self.show_dashboard)

        book_view.pack(
            fill="both",
            expand=True
        )

    def show_authors(self):
        self.clear_screen()

        author_view = AuthorView(self.root,on_back=self.show_dashboard)
        author_view.pack(fill="both", expand=True)

    def show_categories(self):

        self.clear_screen()

        category_view = CategoryView(
            self.root,
            on_back=self.show_dashboard
        )

        category_view.pack(fill="both", expand=True)    

    def show_members(self):

        self.clear_screen()

        member_view = MemberView(
            self.root,
            on_back=self.show_dashboard
        )

        member_view.pack(fill="both", expand=True)   

    def show_issues(self):

        self.clear_screen()

        issue_view = IssueView(
            self.root,
            on_back=self.show_dashboard
       )

        issue_view.pack(fill="both", expand=True)    
    


def main():

    root = tk.Tk()

    root.title("Book Management System")
    root.geometry("1200x720")
    root.minsize(1000, 600)

    app = BookManagementApp(root)

    root.mainloop()


if __name__ == "__main__":
    main()
