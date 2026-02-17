from django.shortcuts import render, get_object_or_404
from .models import Book, Profile, Author, Genre
from django.db.models import Q


# =====================================
# Dashboard / Home Page
# =====================================
def index(req):

    # optimized queryset loading
    books = Book.objects.select_related('author').prefetch_related('genres').all()
    authors = Author.objects.all()

    # counts for dashboard cards
    total_books = books.count()
    total_authors = authors.count()

    # -----------------------
    # Search by book title
    # -----------------------
    search_book = req.GET.get('search_book')
    if search_book:
        books = books.filter(title__icontains=search_book)

    # -----------------------
    # Genre dropdown filter
    # -----------------------
    genres = Genre.objects.all()
    selected_genre = req.GET.get('genre')

    if selected_genre:
        books = books.filter(genres__id=selected_genre)

    context = {
        'books': books,
        'total_books': total_books,
        'authors': authors,
        'total_authors': total_authors,
        'genres': genres,
        'selected_genre': selected_genre,
        'search_book': search_book
    }

    return render(req, 'index.html', context)


# =====================================
# Book Details
# =====================================
def book_details(req, book_id):
    book = get_object_or_404(Book, pk=book_id)
    return render(req, 'book_detail.html', {'book': book})


# =====================================
# Author Details
# =====================================
def author_details(req, author_id):
    author = get_object_or_404(Author, pk=author_id)
    return render(req, 'author_detail.html', {'author': author})


# =====================================
# Profile Details
# =====================================
def profile_details(req, profile_id):
    profile = get_object_or_404(Profile, pk=profile_id)
    return render(req, 'profile_detail.html', {'profile': profile})


# =====================================
# Author View — MULTI FILTER PAGE
# =====================================
def author_view(req):

    # get filter inputs
    author_name = req.GET.get("author")
    pub_year = req.GET.get("year")
    book_name = req.GET.get("book_name")

    # base queryset
    books = Book.objects.select_related('author').all()

    # -----------------------
    # filter by author name
    # -----------------------
    if author_name:
        books = books.filter(author__name__icontains=author_name)

    # -----------------------
    # filter by year >= input
    # -----------------------
    if pub_year and pub_year.isdigit():
        books = books.filter(published_date__year__gte=int(pub_year))

    # -----------------------
    # filter by book title
    # -----------------------
    if book_name:
        books = books.filter(title__icontains=book_name)

    # -----------------------
    # get authors ONLY from filtered books
    # -----------------------
    authors = Author.objects.filter(books__in=books).distinct()

    context = {
        'authors': authors,
        'books': books,  # send filtered books to template
        'author_name': author_name,
        'year': pub_year,
        'book_name': book_name
    }

    return render(req, 'author_view.html', context)


# =====================================
# Separate Genre Search (optional route)
# =====================================
def genre_search(req):

    genres = Genre.objects.all()
    books = Book.objects.all()

    selected_genre = req.GET.get('genre')

    if selected_genre:
        books = books.filter(genres__id=selected_genre)

    context = {
        'genres': genres,
        'books': books,
        'selected_genre': selected_genre
    }

    return render(req, 'index.html', context)