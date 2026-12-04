# backend/goodnews_merch/middleware.py
class NoIndexMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        response["X-Robots-Tag"] = "noindex, nofollow"   # nothing served by Django should ever appear in Google
        return response