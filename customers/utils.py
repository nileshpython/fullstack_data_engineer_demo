from rest_framework.response import Response
from rest_framework import status


def standard_response(msg="", data=None, success=True, error=False, status_code=status.HTTP_200_OK):
    return Response({
        "msg": msg,
        "success": success,
        "error": error,
        "data": data
    }, status=status_code)
