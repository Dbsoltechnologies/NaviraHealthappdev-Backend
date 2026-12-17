from django.http import JsonResponse


def index(request):
    return JsonResponse({"service": "NaviraHealth HIS API", "status": "ok"})


def health(request):
    return JsonResponse({"status": "healthy"})
