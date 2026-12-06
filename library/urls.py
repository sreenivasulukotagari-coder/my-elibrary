
from django.urls import path
from . import views

urlpatterns = [
    path('', views.book_list, name='book_list'),
    path('read/<int:book_id>/', views.read_book, name='read_book'),
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('register/', views.register, name='register'),
    path('login/', views.student_login, name='student_login'),
    path('logout/', views.student_logout, name='student_logout'),
]
