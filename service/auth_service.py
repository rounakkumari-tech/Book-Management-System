from dao.user_dao import UserDAO


class AuthService:

    @staticmethod
    def login(username, password):

        # Check empty username
        if not username or not username.strip():
            raise ValueError("Please enter username")

        # Check empty password
        if not password:
            raise ValueError("Please enter password")

        # Check credentials in database
        result = UserDAO.validate_login(username.strip(), password)

        if result:
            return True

        return False