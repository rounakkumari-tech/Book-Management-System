
from dao.category_dao import CategoryDAO


class CategoryService:

    # =================================
    # VALIDATE CATEGORY
    # =================================

    @staticmethod
    def validate_category(category):

        if not category.category_name:
            raise ValueError("Category name cannot be empty")

        category_name = category.category_name.strip()

        if len(category_name) < 2:
            raise ValueError(
                "Category name must contain at least 2 characters"
            )

        if len(category_name) > 100:
            raise ValueError(
                "Category name cannot exceed 100 characters"
            )

        category.category_name = category_name

    # =================================
    # ADD CATEGORY
    # =================================

    @staticmethod
    def add_category(category):

        CategoryService.validate_category(category)

        return CategoryDAO.add_category(category)

    # =================================
    # GET ALL CATEGORIES
    # =================================

    @staticmethod
    def get_all_categories():

        return CategoryDAO.get_all_categories()

    # =================================
    # GET CATEGORY BY ID
    # =================================

    @staticmethod
    def get_category_by_id(category_id):

        if not category_id or category_id <= 0:
            raise ValueError("Invalid category ID")

        return CategoryDAO.get_category_by_id(category_id)

    # =================================
    # UPDATE CATEGORY
    # =================================

    @staticmethod
    def update_category(category):

        if not category.category_id or category.category_id <= 0:
            raise ValueError("Invalid category ID")

        CategoryService.validate_category(category)

        return CategoryDAO.update_category(category)

    # =================================
    # DELETE CATEGORY
    # =================================

    @staticmethod
    def delete_category(category_id):

        if not category_id or category_id <= 0:
            raise ValueError("Invalid category ID")

        return CategoryDAO.delete_category(category_id)

    # =================================
    # SEARCH CATEGORY
    # =================================

    @staticmethod
    def search_categories(keyword):

        if not keyword or not keyword.strip():
            raise ValueError("Search keyword cannot be empty")

        return CategoryDAO.search_categories(keyword.strip())
