from django.shortcuts import render

from .models import Visit


def index(request):
    total_visits = Visit.objects.count()
    return render(request, "core/banana.html", {"total_visits": total_visits})


def hello(request):
    ip = request.META.get("REMOTE_ADDR")
    Visit.objects.create(ip_address=ip)
    total_visits = Visit.objects.count()
    return render(request, "core/hello.html", {"total_visits": total_visits})
