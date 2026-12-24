
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, logout
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404
from .models import BookView
from django.shortcuts import render
from django.db.models import Q
from .models import Book, VisitorLog
from django.contrib.auth import logout
from django.shortcuts import redirect

def book_list(request):

    # Create a visitor session
    if not request.session.session_key:
        request.session.create()

    session_key = request.session.session_key

    # Record visitor
    VisitorLog.objects.get_or_create(
        session_key=session_key,
        defaults={
            'user': request.user if request.user.is_authenticated else None
        }
    )

    # Update visitor account if they are logged in
    visitor = VisitorLog.objects.get(session_key=session_key)

    if request.user.is_authenticated and visitor.user_id != request.user.id:
        visitor.user = request.user
        visitor.save()

    # Search and category filter
    search_query = request.GET.get('q', '')
    selected_category = request.GET.get('category', '')

    books = Book.objects.all().order_by('-uploaded_at')

    if search_query:
        books = books.filter(
            Q(title__icontains=search_query) |
            Q(author__icontains=search_query)
        )

    if selected_category:
        books = books.filter(category=selected_category)

    categories = Book.objects.values_list(
        'category', flat=True
    ).distinct()

    return render(request, 'library/home.html', {
        'books': books,
        'search_query': search_query,
        'categories': categories,
        'selected_category': selected_category,
    })


def read_book(request, book_id):

    if not request.session.session_key:
        request.session.create()

    book = get_object_or_404(Book, id=book_id)

    BookView.objects.create(
        book=book,
        user=request.user if request.user.is_authenticated else None,
        session_key=request.session.session_key
    )

    return render(request, 'library/read_book.html', {
        'book': book
    })
from django.contrib.auth.models import User
from django.db.models import Count
from .models import BookView, VisitorLog

@staff_member_required
def admin_dashboard(request):
    total_visitors = VisitorLog.objects.count()
    total_members = User.objects.count()
    total_views = BookView.objects.count()

    popular_books = (
        BookView.objects.values('book__title')
        .annotate(total=Count('id'))
        .order_by('-total')
    )

    recent_views = BookView.objects.select_related(
        'book', 'user'
    ).order_by('-viewed_at')[:20]

    return render(request, 'library/admin_dashboard.html', {
        'total_visitors': total_visitors,
        'total_members': total_members,
        'total_views': total_views,
        'popular_books': popular_books,
        'recent_views': recent_views,
    })

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.email = request.POST.get('email', '').strip()
            user.save()

            old_session_key = request.session.session_key

            login(request, user)

            if old_session_key:
                VisitorLog.objects.filter(
                    session_key=old_session_key
                ).update(user=user)

            return redirect('book_list')
    else:
        form = UserCreationForm()

    return render(request, 'library/register.html', {
        'form': form
    })



def student_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            # Remember the visitor's old session
            old_session_key = request.session.session_key

            login(request, user)

            # Link the previous visitor record to this account
            if old_session_key:
                VisitorLog.objects.filter(
                    session_key=old_session_key
                ).update(user=user)

            return redirect('book_list')

        return render(request, 'library/login.html', {
            'error': 'Invalid username or password'
        })

    return render(request, 'library/login.html')

def student_logout(request):
    logout(request)
    return redirect('book_list')
