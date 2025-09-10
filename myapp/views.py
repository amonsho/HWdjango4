from django.shortcuts import render,redirect,get_object_or_404
from .models import Author,Book

def home(request):
    return render(request,'home.html')

def get_books_and_authors(request):
    books = Book.objects.all()
    authors = Author.objects.all()
    return render(request,'list.html',{'books':books,'authors':authors})


def create_book(request):
    authors = Author.objects.all()
    if request.method == 'POST':
        title = request.POST.get('title')
        author_id = request.POST.get('author_id')
        price = request.POST.get('price')
        Book.objects.create(title=title,author=Author.objects.get(id=author_id),price=price)
        return redirect('get')
    return render(request,'cr_book.html',{'authors':authors})

def create_author(request):
    if request.method == 'POST':
        fullname = request.POST.get('fullname')
        username = request.POST.get('username')
        bio = request.POST.get('bio')
        Author.objects.create(fullname=fullname,username=username,bio=bio)
        return redirect('get')
    return render(request,'cr_author.html')

def delete_book(request,id):
    book = get_object_or_404(Book,id=id)
    book.delete()
    return redirect('get')

def delete_author(request,id):
    author = get_object_or_404(Author,id=id)
    author.delete()
    return redirect('get')

def update_author(request,id):
    author = get_object_or_404(Author,id=id)
    if request.method == 'POST':
        author.fullname = request.POST.get('fullname')
        author.username = request.POST.get('username')
        author.bio = request.POST.get('bio')
        author.save()
        return redirect('get')
    return render(request,'cr_author.html')

def update_book(request,id):
    book = get_object_or_404(Book,id=id)
    if request.method == 'POST':
        book.title = request.POST.get('title')
        book.price = request.POST.get('price')
        # book.author = request.POST.get('author')
        book.save()
        return redirect('get')
    return render(request,'cr_book.html')

def details_author(request,id):
    author = get_object_or_404(Author,id=id)
    return render(request,'details_author.html',{'author':author})

def details_book(request,id):
    book = get_object_or_404(Book,id=id)
    return render(request,'details_book.html',{'book':book})







