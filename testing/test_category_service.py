
import sys
import os

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from model.category import Category
from service.category_service import CategoryService


# ADD CATEGORY

category = Category(
    category_name="Science"
)

category_id = CategoryService.add_category(category)

print("Category added successfully!")
print("Category ID:", category_id)


# GET ALL CATEGORIES

categories = CategoryService.get_all_categories()

print("\n===== CATEGORY LIST =====")

for category in categories:

    print(
        category.category_id,
        category.category_name
    )


# SEARCH CATEGORY

print("\n===== SEARCH RESULT =====")

results = CategoryService.search_categories("Science")

for category in results:

    print(
        category.category_id,
        category.category_name
    )
