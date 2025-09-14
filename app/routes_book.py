from fastapi import APIRouter, Depends, HTTPException, status
from bson import ObjectId
from app.database import db
from app.models import Book
from app.auth import get_current_user

router = APIRouter(prefix="/books", tags=["Books"])

@router.post("/")
async def create_book(book: Book, current_user: str = Depends(get_current_user)):
    book_dict = book.model_dump()
    book_dict["owner"] = current_user
    result = await db["books"].insert_one(book_dict)
    return {"id": str(result.inserted_id), "message": "Book added successfully"}

@router.get("/")
async def get_books():  #getting all books
    books = []
    async for book in db["books"].find():
        book["_id"] = str(book["_id"])
        books.append(book)
    return books

@router.get("/{book_id}")
async def get_book(book_id: str): # getting book by the id
    book = await db["books"].find_one({"_id": ObjectId(book_id)})
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    book["_id"] = str(book["_id"])
    return book

@router.put("/{book_id}")  # update book with id
async def update_book(book_id: str, book: Book, current_user: str = Depends(get_current_user)):
    updated = await db["books"].update_one(
        {"_id": ObjectId(book_id), "owner": current_user},
        {"$set": book.model_dump()}
    )
    if updated.modified_count == 0:
        raise HTTPException(status_code=404, detail="Book not found or not owned by user")
    return {"message": "Book updated successfully"}


@router.delete("/{book_id}")   #delete stored book with id 
async def delete_book(book_id: str, current_user: str = Depends(get_current_user)):
    deleted = await db["books"].delete_one(
        {"_id": ObjectId(book_id), "owner": current_user}
    )
    if deleted.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Book not found or not owned by user")
    return {"message": "Book deleted successfully"}
