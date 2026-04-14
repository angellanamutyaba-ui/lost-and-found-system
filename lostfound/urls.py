from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),   # ✅ FIXED
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('add/', views.add_item, name='add_item'),
]
from django.urls import path
from . import views

urlpatterns = [
    path('items/', views.items, name='items'),
]