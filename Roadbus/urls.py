from django.urls import path
from . import views
from .views import logout_view
urlpatterns = [
    path("", views.home, name="home"),
    path("register/", views.register, name="register"),
    path("login/", views.login, name="login"),
    path("search/", views.search, name="search"),
    path("reservation/", views.reservation, name="reservation"),
    path("seebookings/", views.seebookings, name="seebookings"),
    path("feedback/", views.feedback, name="feedback"),
    path('logout/', logout_view, name='logout'),
 
]