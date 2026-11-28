from django.urls import path

from .views import accounts, catalog, home

app_name = "website"

urlpatterns = [
    path("", home.home_view, name="home"),
    path("books/", catalog.book_list, name="books"),
    path("books/<slug:slug>/", catalog.book_detail, name="book_detail"),
    path("about/", catalog.about, name="about"),
    path("contact/", catalog.contact, name="contact"),
    path("login/", accounts.login_view, name="login"),
    path("signup/", accounts.signup_view, name="signup"),
    path("logout/", accounts.logout_view, name="logout"),
]
