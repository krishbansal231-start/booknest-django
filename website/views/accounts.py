from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from ..forms import LoginForm, SignupForm


def login_view(request):
    if request.user.is_authenticated:
        return redirect("website:home")

    form = LoginForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = authenticate(
            request,
            username=form.cleaned_data["email"].lower(),
            password=form.cleaned_data["password"],
        )
        if user is not None:
            login(request, user)
            messages.success(request, "You are logged in.")
            return redirect("website:home")
        messages.error(request, "Email or password is incorrect.")

    return render(request, "website/login.html", {"form": form})


def signup_view(request):
    if request.user.is_authenticated:
        return redirect("website:home")

    form = SignupForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        data = form.cleaned_data
        # create_user hashes the password; plain text is never stored.
        user = User.objects.create_user(
            username=data["email"],
            email=data["email"],
            password=data["password"],
            first_name=data["name"],
        )
        login(request, user)
        messages.success(request, f"Welcome to BookNest, {user.first_name}!")
        return redirect("website:home")

    return render(request, "website/signup.html", {"form": form})


@require_POST
def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect("website:home")
