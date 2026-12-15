
import sys
import os

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from dao.member_dao import MemberDAO
from model.member import Member


# Add member
member = Member(
    member_name="Rahul Sharma",
    email="rahul@gmail.com",
    phone="9876543210"
)

member_id = MemberDAO.add_member(member)

print("Member added successfully!")
print("Member ID:", member_id)


# Display all members
members = MemberDAO.get_all_members()

print("\n===== MEMBER LIST =====")

for m in members:
    print(
        m.member_id,
        m.member_name,
        m.email,
        m.phone
    )
