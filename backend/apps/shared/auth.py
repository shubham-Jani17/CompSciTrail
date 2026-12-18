"""Reusable JWT, login, and safe return-URL helpers."""

from django.conf import settings
from django.utils.http import url_has_allowed_host_and_scheme
from rest_framework_simplejwt.tokens import RefreshToken


def get_safe_return_url(request, default="/"):
    """Return a validated same-host redirect URL from request params, or default."""
    candidate = (
        request.POST.get("next")
        or request.GET.get("next")
        or request.POST.get("return_url")
        or request.GET.get("return_url")
        or ""
    ).strip()

    if candidate and url_has_allowed_host_and_scheme(
        url=candidate,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        return candidate
    return default


def issue_jwt_pair(user):
    """Generate a SimpleJWT access and refresh token pair for an authenticated user."""
    refresh = RefreshToken.for_user(user)
    return {
        "access": str(refresh.access_token),
        "refresh": str(refresh),
    }


def build_login_prompt_context(request, message="Please sign in to continue."):
    """Build reusable dialog context for prompting unauthenticated users to log in."""
    return {
        "dialog_id": "authPromptDialog",
        "title": "Sign In Required",
        "message": message,
        "confirm_label": "Go to Login",
        "confirm_variant": "primary",
        "confirm_url": f"{settings.LOGIN_URL}?next={get_safe_return_url(request, default=request.path)}",
        "cancel_label": "Cancel",
    }
