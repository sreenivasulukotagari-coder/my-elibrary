from django.contrib import admin
from .models import Book
from .models import VisitorLog
from .models import BookView

@admin.register(BookView)
class BookViewAdmin(admin.ModelAdmin):
    list_display = ('book', 'visitor_email', 'viewed_at')
    list_filter = ('book', 'viewed_at')
    search_fields = ('book__title', 'user__email')

    def visitor_email(self, obj):
        if obj.user:
            return obj.user.email
        return "Anonymous visitor"

    visitor_email.short_description = "Visitor Email"


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'uploaded_at')
    search_fields = ('title', 'author', 'category')
    list_filter = ('category',)

@admin.register(VisitorLog)
class VisitorLogAdmin(admin.ModelAdmin):
    list_display = (
        'session_key',
        'visitor_email',
        'visited_at'
    )

    list_filter = ('visited_at',)
    search_fields = ('session_key', 'user__email')

    def visitor_email(self, obj):
        if obj.user:
            return obj.user.email
        return "Anonymous visitor"

    visitor_email.short_description = "Visitor Email"
