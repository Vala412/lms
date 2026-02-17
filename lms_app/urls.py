from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="home"),

    path('books/<int:book_id>/', views.book_details, name="book_details"),

    path('authors/', views.author_view, name="author_view"),
    path('authors/<int:author_id>/', views.author_details, name="author_details"),

    path('profiles/<int:profile_id>/', views.profile_details, name="profile_details"),

    path('genre-search/', views.genre_search, name="genre_search"),
]