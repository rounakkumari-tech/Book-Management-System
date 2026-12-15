
import sys
import os

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from model.book_issue import BookIssue

issue = BookIssue(
    issue_id=1,
    book_id=5,
    member_id=2,
    issue_date="2026-11-12",
    due_date="2026-11-26",
    status="Issued"
)

print("Issue ID:", issue.issue_id)
print("Book ID:", issue.book_id)
print("Member ID:", issue.member_id)
print("Issue Date:", issue.issue_date)
print("Due Date:", issue.due_date)
print("Status:", issue.status)
