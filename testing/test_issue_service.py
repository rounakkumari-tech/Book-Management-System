
import sys
import os

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from model.book_issue import BookIssue
from service.issue_service import IssueService


issue = BookIssue(
    book_id=5,
    member_id=1,
    issue_date="2026-11-12",
    due_date="2026-11-26"
)

try:

    IssueService.validate_issue(issue)

    print("Issue validation successful!")

except ValueError as e:

    print("Validation error:", e)
