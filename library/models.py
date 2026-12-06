from django.db import models


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=150)
    category = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    cover = models.ImageField(
    upload_to='books/covers/',
    blank=True,
    null=True

    )

    pdf_file = models.FileField(
        upload_to='books/pdfs/'
    )

    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

from django.conf import settings

class VisitorLog(models.Model):
    session_key = models.CharField(
        max_length=100,
        unique=True
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    visited_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.session_key

class BookView(models.Model):
    book = models.ForeignKey(
        Book,
        on_delete=models.CASCADE
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    session_key = models.CharField(max_length=100)

    viewed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.book.title

    
