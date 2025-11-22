from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('admin-home/', views.admin_home, name='admin_home'),
    path('add-author/', views.add_author, name='add_author'),
    path('authors/', views.author_list, name='author_list'),
    path('add-book/', views.add_book, name='add_book'),
    path('books/', views.book_list, name='book_list'),

    path('user-home/', views.user_home, name='user_home'),
    path('borrow-book/', views.borrow_book, name='borrow_book'),
    path('borrowers/', views.borrow_list, name='borrow_list'),
]
