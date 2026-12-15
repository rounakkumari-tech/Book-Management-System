
from dao.author_dao import AuthorDAO


class AuthorService:

    @staticmethod
    def validate_author(author):

        # Validate author name
        if not author.author_name or not author.author_name.strip():
            raise ValueError("Author name cannot be empty")

        if len(author.author_name.strip()) < 2:
            raise ValueError("Author name must contain at least 2 characters")

        # Validate country
        if not author.country or not author.country.strip():
            raise ValueError("Country cannot be empty")

    @staticmethod
    def add_author(author):

        AuthorService.validate_author(author)

        return AuthorDAO.add_author(author)

    @staticmethod
    def get_all_authors():

        return AuthorDAO.get_all_authors()

    @staticmethod
    def get_author_by_id(author_id):

        if not author_id or author_id <= 0:
            raise ValueError("Invalid author ID")

        return AuthorDAO.get_author_by_id(author_id)

    @staticmethod
    def update_author(author):

        if not author.author_id or author.author_id <= 0:
            raise ValueError("Invalid author ID")

        AuthorService.validate_author(author)

        return AuthorDAO.update_author(author)

    @staticmethod
    def delete_author(author_id):

        if not author_id or author_id <= 0:
            raise ValueError("Invalid author ID")

        return AuthorDAO.delete_author(author_id)

    @staticmethod
    def search_authors(keyword):

        if not keyword or not keyword.strip():
            raise ValueError("Search keyword cannot be empty")

        return AuthorDAO.search_authors(keyword.strip())
