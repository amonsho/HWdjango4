from django.urls import path
from .views import home,create_book,get_books_and_authors,delete_book,create_author,delete_author,update_author,update_book,details_author,details_book

urlpatterns = [
    path('home/',home,name='home'),
    path('add_book/',create_book,name='add_book'),
    path('add_author/',create_author,name='add_author'),
    path('get/',get_books_and_authors,name='get'),
    path('deletebook/<int:id>',delete_book,name='deletebook'),
    path('deleteauthor/<int:id>',delete_author,name='deleteauthor'),
    path('updateauthor/<int:id>',update_author,name='updateauthor'),
    path('updatebook/<int:id>',update_book,name='updatebook'),
    path('authorid/<int:id>',details_author,name='authorid'),
    path('bookid/<int:id>',details_book,name='bookid')

]