
import sys
import os

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from model.member import Member
from service.member_service import MemberService


member = Member(
    member_name="Rahul Sharma",
    email="rahul@gmail.com",
    phone="9876543210"
)

try:
    MemberService.validate_member(member)

    print("Member validation successful!")

except ValueError as e:
    print("Validation error:", e)
