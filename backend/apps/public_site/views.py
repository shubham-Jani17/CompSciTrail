from django.shortcuts import render
from apps.shared.auth import build_login_prompt_context


def home(request):
    context = {
        "brand_name": "CompSciTrail",
        "brand_url": "/",
        "nav_items": [
            {"label": "Home", "url": "/", "active": True},
            {"label": "Curriculum", "url": "/curriculum/"},
            {"label": "User Panel", "url": "/accounts/"},
            {"label": "Web Admin", "url": "/web-admin/"},
        ],
        "nav_actions": [
            {"label": "Sign In", "url": "/accounts/login/", "variant": "outline-primary"},
        ],
        "sample_headings": ["Topic", "Level", "Status"],
        "sample_rows": [
            ["Data Structures", "Beginner", "Available"],
            ["Algorithms", "Intermediate", "Available"],
        ],
        "login_prompt": build_login_prompt_context(request),
    }
    return render(request, "public_site/home.html", context)
