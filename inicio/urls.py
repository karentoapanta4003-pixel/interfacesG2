from django.contrib import admin
from django.urls import path, include

from . import views

urlpatterns =[
    path('',views.inicio, name='inicio'),
    path('book/', views.book, name='book'),
    path('login/',views.login_view, name='login')
]