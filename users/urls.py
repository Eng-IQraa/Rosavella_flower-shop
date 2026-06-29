from django.urls import path
from . import views
urlpatterns = [
    path("register",views.useRegistration, name ='register'),
    path("login", views.loginpage , name = 'login')
    ]