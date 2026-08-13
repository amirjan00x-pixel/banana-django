from django.shortcuts import render

from .models import Visit


def _count_visits():
    try:
        return Visit.objects.count()
    except Exception:
        return 0


def index(request):
    total_visits = _count_visits()
    return render(request, "core/banana.html", {"total_visits": total_visits})


def hello(request):
    try:
        ip = request.META.get("REMOTE_ADDR")
        Visit.objects.create(ip_address=ip)
    except Exception:
        pass
    total_visits = _count_visits()
    return render(request, "core/hello.html", {"total_visits": total_visits})
