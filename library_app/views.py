from django.shortcuts import render, redirect
from django.db import IntegrityError
from .models import Author, Book, Borrower

# ---------------------------
# HOME PAGE (Admin OR User)
# ---------------------------
def home(request):
    return render(request, 'home.html')

# ---------------------------
# ADMIN PAGES
# ---------------------------
def admin_home(request):
    return render(request, 'admin_home.html')

def add_author(request):
    if request.method == "POST":
        name = request.POST['name']
        email = request.POST['email']

        try:
            Author.objects.create(name=name, email=email)
            return render(request, "success.html", {"msg": "Author Added Successfully!"})
        except IntegrityError:
            return render(request, "add_author.html", {"error": "Email already exists!"})

    return render(request, "add_author.html")

def author_list(request):
    authors = Author.objects.all()
    return render(request, 'author_list.html', {'authors': authors})

def add_book(request):
    authors = Author.objects.all()
    if request.method == "POST":
        title = request.POST['title']
        author_id = request.POST['author']
        published_date = request.POST['published_date']
        available_copies = request.POST['available_copies']

        if title and author_id and published_date and available_copies:
            Book.objects.create(
                title=title,
                author_id=author_id,
                published_date=published_date,
                available_copies=available_copies
            )
            return render(request, "success.html", {"msg": "Book Added Successfully!"})
        else:
            return render(request, "add_book.html", {"authors": authors, "error": "All fields are required!"})

    return render(request, 'add_book.html', {'authors': authors})

def book_list(request):
    books = Book.objects.all()
    return render(request, 'book_list.html', {'books': books})

# ---------------------------
# USER PAGES
# ---------------------------
def user_home(request):
    return render(request, 'user_home.html')

def borrow_book(request):
    books = Book.objects.all()
    if request.method == "POST":
        book_id = request.POST['book']
        name = request.POST['name']
        email = request.POST['email']
        return_date = request.POST['return_date']

        book = Book.objects.get(id=book_id)
        if book.available_copies > 0:
            Borrower.objects.create(
                name=name,
                email=email,
                book=book,
                return_date=return_date
            )
            book.available_copies -= 1
            book.save()
            return render(request, "success.html", {"msg": "Book Borrowed Successfully!"})
        else:
            return render(request, "borrow_book.html", {"books": books, "error": "No copies available!"})

    return render(request, 'borrow_book.html', {'books': books})

def borrow_list(request):
    borrows = Borrower.objects.all()
    return render(request, 'borrow_list.html', {'borrows': borrows})
