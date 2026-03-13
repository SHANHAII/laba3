class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
    
    def display_info(self):
        print(f"Название: {self.title}, Автор: {self.author}")

title = input("Введите название книги: ")
author = input("Введите автора книги: ")
book = Book(title, author)
book.display_info()