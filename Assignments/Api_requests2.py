# Assignment

# Here is your opportunity to keep learning!

# Add a new field to Book and BookRequest called published_date: int (for example, published_date: int = 2012). So, this book as published on the year of 2012.

# Enhance each Book to now have a published_date

# Then create a new GET Request method to filter by published_date



from fastapi import FastAPI,Path, HTTPException
from pydantic import BaseModel, Field
from Data.Books import Books

class BookRequest(BaseModel):
    id:int
    title:str = Field(min_length=3)
    author: str
    published_year: int
    published_date: int
    genre: str

app = FastAPI()

@app.get("/books/{date}")
def get_book_by_published_date(date:int):
    books = []
    for book in Books:
        if(book["published_date"] == date):
            books.append(book)
    if(len(books)>=1):
        return books
    return []

@app.delete("/books/{id}")
def delete_book_by_id(id:int):
    for book in Books:
        if(book['id'] == id):
            Books.remove(book)
            return {
                "message":"Requested book has been deleted",
                "remainin_books":Books
            }
    raise HTTPException(status_code=404, detail="Item has been deleted already")
    
@app.put("/books/{id}")
def update_book_by_id(id:int, update_book:BookRequest):
    for book in Books:
        if(book['id'] == id):
            book['genre'] = update_book.genre
            return book

@app.post("/books/new")
def create_new_book(update_book:BookRequest):
    Books.append(update_book)
    return Books