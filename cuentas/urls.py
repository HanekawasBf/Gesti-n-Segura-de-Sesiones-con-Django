from django.contrib.auth.views import LogoutView
from django.urls import path
from . import views

urlpatterns = [
    path("login/", views.Login.as_view(), name="login"),
    path("perfil/", views.perfil, name="perfil"),
    path("logout/", LogoutView.as_view(), name="logout"),
]
