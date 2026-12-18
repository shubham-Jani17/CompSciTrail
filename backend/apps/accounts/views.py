from django.contrib.auth import authenticate, login
from django.shortcuts import redirect, render
from apps.shared.auth import build_login_prompt_context, get_safe_return_url


def dashboard(request):
    context = {
        "brand_name": "CompSciTrail — User Panel",
        "brand_url": "/accounts/",
        "nav_items": [
            {"label": "Public Site", "url": "/"},
            {"label": "Dashboard", "url": "/accounts/", "active": True},
        ],
        "nav_actions": [
            {"label": "Sign In", "url": "/accounts/login/", "variant": "outline-primary"},
        ],
        "headings": ["Course", "Progress", "Action"],
        "rows": [],
        "login_prompt": build_login_prompt_context(request),
    }
    return render(request, "accounts/dashboard.html", context)


def login_view(request):
    return_url = get_safe_return_url(request, default="/accounts/")
    error_message = None
    status_code = 200

    if request.method == "POST":
        username = (request.POST.get("username") or "").strip()
        password = request.POST.get("password") or ""
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect(return_url)
        error_message = "Invalid username or password."
        status_code = 401

    context = {
        "brand_name": "CompSciTrail",
        "brand_url": "/",
        "nav_items": [
            {"label": "Home", "url": "/"},
            {"label": "User Panel", "url": "/accounts/"},
        ],
        "return_url": return_url,
        "error_message": error_message,
    }
    return render(request, "accounts/login.html", context, status=status_code)
