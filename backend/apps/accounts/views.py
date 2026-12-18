from django.shortcuts import render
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
    context = {
        "brand_name": "CompSciTrail",
        "brand_url": "/",
        "nav_items": [
            {"label": "Home", "url": "/"},
            {"label": "User Panel", "url": "/accounts/"},
        ],
        "return_url": get_safe_return_url(request, default="/accounts/"),
    }
    return render(request, "accounts/login.html", context)
