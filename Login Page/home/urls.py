from django.contrib import admin
from django.urls import path, include
from home import views
from home.models import Note

urlpatterns = [
    path('', views.home_view, name='home'),
    path('login', views.loginUser, name='login'),
    path('logout', views.logoutUser, name='logout'),
]
