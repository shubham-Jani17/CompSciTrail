"""Reusable DRF API response helpers."""

from rest_framework import status as http_status
from rest_framework.response import Response


def api_success(data=None, message="OK", status=http_status.HTTP_200_OK):
    """Return a standardized success response envelope."""
    return Response(
        {
            "success": True,
            "message": message,
            "data": data,
        },
        status=status,
    )


def api_error(message="Request failed.", errors=None, status=http_status.HTTP_400_BAD_REQUEST):
    """Return a standardized error response envelope."""
    return Response(
        {
            "success": False,
            "message": message,
            "errors": errors or {},
        },
        status=status,
    )
