from django.shortcuts import render


def index(request):
    context = {
        "brand_name": "CompSciTrail",
        "brand_url": "/",
        "nav_items": [
            {"label": "Home", "url": "/"},
            {"label": "Curriculum", "url": "/curriculum/", "active": True},
            {"label": "User Panel", "url": "/accounts/"},
            {"label": "Web Admin", "url": "/web-admin/"},
        ],
        "headings": ["Module", "Category", "Status"],
        "rows": [],
    }
    return render(request, "curriculum/index.html", context)
