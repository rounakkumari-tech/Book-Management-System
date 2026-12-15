
import re

from dao.member_dao import MemberDAO


class MemberService:

    @staticmethod
    def validate_member(member):

        # Validate member name
        if not member.member_name or not member.member_name.strip():
            raise ValueError("Member name cannot be empty")

        member.member_name = member.member_name.strip()

        if len(member.member_name) < 2:
            raise ValueError("Member name must contain at least 2 characters")

        if len(member.member_name) > 100:
            raise ValueError("Member name cannot exceed 100 characters")

        # Validate email
        if not member.email or not member.email.strip():
            raise ValueError("Email cannot be empty")

        member.email = member.email.strip()

        email_pattern = r"^[\w.-]+@[\w.-]+\.[A-Za-z]{2,}$"

        if not re.match(email_pattern, member.email):
            raise ValueError("Please enter a valid email address")

        # Validate phone
        if not member.phone:
            raise ValueError("Phone number cannot be empty")

        member.phone = str(member.phone).strip()

        if not re.fullmatch(r"\d{10}", member.phone):
            raise ValueError("Phone number must contain exactly 10 digits")

    @staticmethod
    def add_member(member):

        MemberService.validate_member(member)

        return MemberDAO.add_member(member)

    @staticmethod
    def get_all_members():

        return MemberDAO.get_all_members()

    @staticmethod
    def get_member_by_id(member_id):

        if not member_id or member_id <= 0:
            raise ValueError("Invalid member ID")

        return MemberDAO.get_member_by_id(member_id)

    @staticmethod
    def update_member(member):

        if not member.member_id or member.member_id <= 0:
            raise ValueError("Invalid member ID")

        MemberService.validate_member(member)

        return MemberDAO.update_member(member)

    @staticmethod
    def delete_member(member_id):

        if not member_id or member_id <= 0:
            raise ValueError("Invalid member ID")

        return MemberDAO.delete_member(member_id)

    @staticmethod
    def search_members(keyword):

        if not keyword or not keyword.strip():
            raise ValueError("Search keyword cannot be empty")

        return MemberDAO.search_members(keyword.strip())
