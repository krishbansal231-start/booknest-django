from django.contrib import messages
from django.http import Http404
from django.shortcuts import redirect, render

from ..data import BOOKS, CATEGORIES, get_book, get_category


def book_list(request):
    query = request.GET.get("q", "").strip()
    category_slug = request.GET.get("category", "").strip()

    books = BOOKS
    if category_slug:
        books = [b for b in books if b["category"] == category_slug]
    if query:
        needle = query.lower()
        books = [b for b in books if needle in b["title"].lower() or needle in b["author"].lower()]

    context = {
        "books": books,
        "categories": CATEGORIES,
        "active_category": get_category(category_slug),
        "query": query,
    }
    return render(request, "website/books.html", context)


def book_detail(request, slug):
    book = get_book(slug)
    if book is None:
        raise Http404("Book not found")
    related = [b for b in BOOKS if b["category"] == book["category"] and b["slug"] != slug]
    context = {"book": book, "category": get_category(book["category"]), "related": related}
    return render(request, "website/book_detail.html", context)


def about(request):
    return render(request, "website/about.html")


def contact(request):
    """Demo contact form: validates on the server and shows a message. Nothing is stored."""
    book = get_book(request.GET.get("book", ""))
    initial_message = f"I would like to order “{book['title']}”." if book else ""

    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        message = request.POST.get("message", "").strip()

        errors = []
        if not name:
            errors.append("Enter your name.")
        if "@" not in email or "." not in email.split("@")[-1]:
            errors.append("Enter a valid email address.")
        if len(message) < 10:
            errors.append("Write a message of at least 10 characters.")

        if errors:
            for error in errors:
                messages.error(request, error)
            return render(request, "website/contact.html",
                          {"name": name, "email": email, "message": message})

        messages.success(request, f"Thanks {name}, we have received your message and will reply by email.")
        return redirect("website:contact")

    return render(request, "website/contact.html", {"message": initial_message})
