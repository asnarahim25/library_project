from django.db import models
from django.utils import timezone

class Author(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books')
    published_date = models.DateField()
    available_copies = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title

# Add this function before the Borrower model
def today():
    return timezone.now().date()

class Borrower(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='borrowers')
    borrowed_date = models.DateField(default=today)  # callable, evaluated on creation
    return_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.name} borrowed {self.book.title}"
