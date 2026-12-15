import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

from model.author import Author
from service.author_service import AuthorService


# Add author
author = Author(
    author_name="Amit Sharma",
    country="India"
)

try:

    result = AuthorService.add_author(author)

    print("Author added successfully!")
    print("Author ID:", result)

    # Display all authors
    authors = AuthorService.get_all_authors()

    print("\n===== AUTHOR LIST =====")

    for a in authors:
        print(
            a.author_id,
            a.author_name,
            a.country
        )

except Exception as e:
    print("Error:", e)