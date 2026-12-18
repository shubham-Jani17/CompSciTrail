from django.shortcuts import render
from apps.shared.auth import build_login_prompt_context


def dashboard(request):
    context = {
        "brand_name": "CompSciTrail — Web Admin",
        "brand_url": "/web-admin/",
        "nav_items": [
            {"label": "Public Site", "url": "/"},
            {"label": "Admin Panel", "url": "/web-admin/", "active": True},
        ],
        "nav_actions": [
            {"label": "Sign In", "url": "/accounts/login/", "variant": "outline-secondary"},
        ],
        "headings": ["Resource", "Category", "Status"],
        "rows": [],
        "login_prompt": build_login_prompt_context(request),
    }
    return render(request, "web_admin/dashboard.html", context)
