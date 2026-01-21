# strategies/middleware.py
from rest_framework.response import Response
from strategies.resolver import get_strategy
from strategies.types import FAIL_FAST

class FailureStrategyMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        try:
            return self.get_response(request)

        except Exception as e:
            view_name = request.resolver_match.view_name
            strategy = get_strategy(view_name)

            if strategy == FAIL_FAST:
                raise e  # bubble up error immediately

            # FAIL-SAFE behavior
            return Response({
                "status": "degraded",
                "message": "Temporary issue, fallback response served"
            }, status=200)
