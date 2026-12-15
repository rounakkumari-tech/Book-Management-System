import sys
import os

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from model.member import Member

member = Member(
    member_id=1,
    member_name="Rahul Sharma",
    email="rahul@gmail.com",
    phone="9876543210"
)

print("Member ID:", member.member_id)
print("Member Name:", member.member_name)
print("Email:", member.email)
print("Phone:", member.phone)