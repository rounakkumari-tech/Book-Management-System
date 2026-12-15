
import sys
import os

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from model.book_issue import BookIssue
from dao.issue_dao import IssueDAO


# Use existing book and member IDs from your database
issue = BookIssue(
    book_id=5,
    member_id=1,
    issue_date="2026-11-12",
    due_date="2026-11-26"
)

try:

    issue_id = IssueDAO.issue_book(issue)

    print("Book issued successfully!")
    print("Issue ID:", issue_id)

    print("\n===== ISSUE RECORDS =====")

    issues = IssueDAO.get_all_issues()

    for row in issues:
        print(row)

except Exception as e:

    print("Error:", e)
