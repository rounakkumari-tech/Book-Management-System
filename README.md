📚 Book Management System

A desktop application for managing a small library or bookstore, built with Python ,Tkinter and MySQL. It covers books, authors, categories, members and book issue/return tracking, with a dashboard that summarises the library at a glance.

✨ Features

*Secure login screen –> only registered users can open the application

*Dashboard –> live statistics:
  - Total books, authors, categories and members
  - Issued books, returned books and overdue books
  - Total available stock

*Book management –> add, view, update, delete and search books by title
  - Unique ISBN validation (duplicates are blocked)
  - Each book is linked to an author and a category

*Author management –> add, view, update, delete, and search by name or country

*Category management –> add, view, update, delete and search categories

*Member management –> add, view, update, delete, and search by name, email or phone

*Issue & return system
  - Issue a book to a member with an issue date and due date
  - Stock is decreased automatically when a book is issued and increased when it is returned
  - Prevents issuing out-of-stock books, unknown books or unknown members
  - Prevents returning the same book twice
  - Search issue records by book title, member name or issue ID

🛠️ Tech Stack

| Layer        | Technology                  |
|--------------|-----------------------------|
| Language     | Python 3.8+                 |
| GUI          | Tkinter                     |
| Database     | MySQL                       |
| DB Driver    | `mysql-connector-python`    |

🏗️ Architecture

The project follows a clean layered structure that separates the UI, business data and database access:
UI (Tkinter views)  →  DAO (SQL queries)  →  MySQL Database
                           ↑
                     Model (data classes)

- Model–> plain Python classes (Book, Author, Category, Member, BookIssue, User) that represent table rows
- DAO (Data Access Object) – each DAO class holds all SQL operations for one table, using parameterised queries
- UI – Tkinter screens that call the DAO classes
- Config – a single `DBConnection` class that creates the MySQL connection

📁 Project Structure


book-management-system/
│
├── main.py                      # Application entry point & screen navigation
│
├── config/
│   └── db_connection.py         # MySQL connection setup
│
├── model/
│   ├── author.py
│   ├── book.py
│   ├── book_issue.py
│   ├── category.py
│   ├── member.py
│   └── user.py
│
├── dao/
│   ├── author_dao.py
│   ├── book_dao.py
│   ├── category_dao.py
│   ├── dashboard_dao.py
│   ├── issue_dao.py
│   ├── member_dao.py
│   └── user_dao.py
│
├── ui/
│   ├── login_view.py
│   ├── dashboard.py
│   ├── book_view.py
│   ├── author_view.py
│   ├── category_view.py
│   ├── member_view.py
│   └── issue_view.py
│
├── database/
│   └── database_book_management.sql   # Schema + sample data
│
└── README.md

🗄️ Database Schema

Database name: `book_management`

| Table         | Purpose                                         |
|---------------|-------------------------------------------------|
| `authors`     | Author name and country                         |
| `categories`  | Unique book categories                          |
| `books`       | Title, ISBN, price, quantity, author & category |
| `members`     | Library members with contact details            |
| `book_issues` | Issue/return records with due dates and status  |
| `users`       | Login credentials for the application           |

Relationships

- `books.author_id` → `authors.author_id`
- `books.category_id` → `categories.category_id`
- `book_issues.book_id` → `books.book_id`
- `book_issues.member_id` → `members.member_id`

Constraints: `price >= 0`, `quantity >= 0`, unique `isbn`, unique `category_name`, unique member `email`, unique `username`.

🚀 Getting Started

1. Prerequisites
- Python 3.8 or higher
- MySQL Server 8.0 or higher
- Tkinter (included with most Python installations)

 2. Clone the repository
bash
git clone https://github.com/rounak-tech/book-management-system.git
cd book-management-system

3. Install dependencies
bash
pip install mysql-connector-python

 4. Set up the database
Open MySQL and run the provided script:
bash
mysql -u root -p < database/database_book_management.sql

 5. Configure the database connection

Edit `config/db_connection.py` with your own MySQL details:

python
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="YOUR_MYSQL_PASSWORD",
    database="book_management")

6. Run the application

bash
python main.py


🔑 Default Login

| Username | Password   |
|----------|------------|
| `admin`  | `admin123` |

🧭 How to Use

1. Log in with the admin credentials.
2. From the Dashboard, open any module: Books, Authors, Categories, Members or Issues.
3. Add authors and categories first, then add books that reference them.
4. Register members, then use the Issues screen to issue and return books.
5. Return to the dashboard at any time to see updated statistics.

🔒 Design Highlights

- Parameterised SQL queries throughout, which protects against SQL injection
- Transactions with row locking (`SELECT ... FOR UPDATE`) when issuing and returning books, so stock and issue records always stay consistent
- Rollback on failure – if any step of an operation fails, no partial data is saved
- Connections and cursors are always closed in `finally` blocks


👩‍💻 Author
Rounak Kumari
Aspiring Data Analyst
GitHub: [rounakkumari-tech](https://github.com/rounakkumari-tech)

