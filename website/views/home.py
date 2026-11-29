from django.shortcuts import render

from ..data import BOOKS, CATEGORIES


def home_view(request):
    """Render the homepage with featured books, categories and new arrivals."""
    context = {
        "page_title": "Welcome to BookNest",
        "spine_books": BOOKS[:6],
        "featured": BOOKS[:4],
        "new_arrivals": BOOKS[4:],
        "categories": CATEGORIES,
    }
    return render(request, "website/home.html", context)
