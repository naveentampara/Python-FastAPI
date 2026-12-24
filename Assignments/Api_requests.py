# 1. Create a new API Endpoint that can fetch all books from a specific author using either Path Parameters or Query Parameters.

from fastapi import FastAPI
from Data.Books import Books

app = FastAPI()


@app.get("/books/{author_name}")
def get_books_by_author_name(author_name:str):
    author_books = []
    for book in Books:
       if(book["author"].casefold() == author_name.casefold()):
            author_books.append(book)
    return author_books

@app.get("/books")
def get_books_by_author(author:str):
        author_books = []
        for book in Books:
            if(book["author"].casefold() == author.casefold()):
                author_books.append(book)
        return author_books