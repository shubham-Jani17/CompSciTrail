from django.urls import path
from . import views

app_name = "web_admin"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
]
