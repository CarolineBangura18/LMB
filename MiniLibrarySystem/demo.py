# demo.py
from operations import *

print(add_book("978001", "Python Basics", "Sana", "Non-Fiction", 3))
print(add_member(1, "Caroline Bangura", "caroline@email.com"))
print(search_books("Python"))
print(borrow_book(1, "978001"))
print(return_book(1, "978001"))
