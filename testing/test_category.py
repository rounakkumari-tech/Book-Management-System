
import sys
import os

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from model.category import Category

category = Category(
    category_id=1,
    category_name="Programming"
)

print("Category ID:", category.category_id)
print("Category Name:", category.category_name)
