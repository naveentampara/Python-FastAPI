from fastapi import FastAPI
from Data.Books import Books

app = FastAPI()

@app.get("/books")
def get_all_books():
    return { "books": Books}

@app.get("/books/{book_id}")
def get_book_by_id(book_id:int):
    for book in Books:
        print(f"Book_id : {book_id}{book["id"]}")
        if(book["id"] == book_id):
            return book
        

@app.get("/publish/{year}")
def get_publish_year_books(year:int):
    for book in Books:
        print(f"{year}{book['published_year']}")
        if(book["published_year"] == year):
            return book
    return "No Book was published in this year"