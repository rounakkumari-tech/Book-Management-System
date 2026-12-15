
from datetime import date

from dao.issue_dao import IssueDAO


class IssueService:

    @staticmethod
    def validate_issue(issue):

        # Validate book ID
        if not isinstance(issue.book_id, int) or issue.book_id <= 0:
            raise ValueError("Invalid Book ID")

        # Validate member ID
        if not isinstance(issue.member_id, int) or issue.member_id <= 0:
            raise ValueError("Invalid Member ID")

        # Validate dates
        if not issue.issue_date or not issue.due_date:
            raise ValueError("Issue date and due date are required")

        try:
            issue_date = date.fromisoformat(str(issue.issue_date))
            due_date = date.fromisoformat(str(issue.due_date))

        except ValueError:
            raise ValueError("Dates must use YYYY-MM-DD format")

        if due_date <= issue_date:
            raise ValueError("Due date must be after issue date")

    @staticmethod
    def issue_book(issue):

        IssueService.validate_issue(issue)

        return IssueDAO.issue_book(issue)

    @staticmethod
    def get_all_issues():

        return IssueDAO.get_all_issues()

    @staticmethod
    def get_issue_by_id(issue_id):

        if not isinstance(issue_id, int) or issue_id <= 0:
            raise ValueError("Invalid Issue ID")

        return IssueDAO.get_issue_by_id(issue_id)

    @staticmethod
    def return_book(issue_id):

        if not isinstance(issue_id, int) or issue_id <= 0:
            raise ValueError("Invalid Issue ID")

        return IssueDAO.return_book(issue_id)

    @staticmethod
    def search_issues(keyword):

        if not keyword or not keyword.strip():
            raise ValueError("Search keyword cannot be empty")

        return IssueDAO.search_issues(keyword.strip())
