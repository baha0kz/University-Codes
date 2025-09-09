# Exercise 1: Book
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
    
    def read(self):
        print(f"Reading {self.title} by {self.author}")

    def details(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Pages: {self.pages}")
class EBook(Book):
    def __init__(self, title, author, file_size):
        super().__init__(title, author)
        self.file_size = file_size

    def download(self):
        print(f"Downloading '{self.title}' by {self.author}... File size: {self.file_size} MB")
