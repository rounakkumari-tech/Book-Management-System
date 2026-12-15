
class BookIssue:

    def __init__(
        self,
        issue_id=None,
        book_id=None,
        member_id=None,
        issue_date=None,
        due_date=None,
        return_date=None,
        status="Issued"
    ):

        self.issue_id = issue_id
        self.book_id = book_id
        self.member_id = member_id
        self.issue_date = issue_date
        self.due_date = due_date
        self.return_date = return_date
        self.status = status
