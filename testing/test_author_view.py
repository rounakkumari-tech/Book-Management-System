import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

import tkinter as tk
from ui.author_view import AuthorView

root = tk.Tk()

root.title("Author Management")
root.geometry("900x550")
root.minsize(800, 500)
# root.geometry("1100x700")

app = AuthorView(root)
app.pack(fill="both", expand=True)

root.mainloop()