
import sys
import os

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from model.category import Category
from dao.category_dao import CategoryDAO


# ADD CATEGORY

category = Category(
    category_name="Data Analytics"
)

category_id = CategoryDAO.add_category(category)

print("Inserted Category ID:", category_id)


# GET ALL CATEGORIES

categories = CategoryDAO.get_all_categories()

print("\n===== CATEGORY LIST =====")

for category in categories:

    print(
        category.category_id,
        category.category_name
    )
