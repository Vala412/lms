from django.db import models
from django.core.validators import MinValueValidator


class Author(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField(blank=True, null=True)
    birth_date = models.DateField(null=True, blank=True)
    bio = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Profile(models.Model):
    author = models.OneToOneField(
        Author,
        on_delete=models.CASCADE,
        related_name="profile"
    )
    website = models.URLField(blank=True)
    city = models.CharField(max_length=120, blank=True)

    def __str__(self):
        return f"{self.author.name} Profile"


class Genre(models.Model):
    name = models.CharField(max_length=120, unique=True)

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField(max_length=250)
    author = models.ForeignKey(
        Author,
        on_delete=models.CASCADE,
        related_name="books"
    )

    published_date = models.DateField()
    language = models.CharField(max_length=50, default="English")
    pages = models.PositiveIntegerField(
        validators=[MinValueValidator(1)],
        null=True,
        blank=True
    )

    genres = models.ManyToManyField(
        Genre,
        related_name="books",
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title