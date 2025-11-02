
from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.home, name='home'),
    path('register', views.register, name='register'),
    path('login', views.login, name='login'),
    path('logout', views.logout_view, name='logout'),
    path('toggle/<int:task_id>/', views.toggle_task, name='toggle_task'),
    path('delete/<int:id>', views.delete, name='delete'),
]
