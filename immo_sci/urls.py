from django.contrib import admin
from django.http import HttpResponse, JsonResponse
from django.urls import path
from django.views.decorators.http import require_safe


@require_safe
def home(request):
    return HttpResponse(
        '<!doctype html><html lang="fr"><meta charset="utf-8">'
        '<title>Immo SCI</title><h1>Immo SCI</h1>'
        '<a href="/admin/">Administration</a></html>'
    )


@require_safe
def health(request):
    return JsonResponse({"status": "ok"})


urlpatterns = [
    path("", home, name="home"),
    path("health/", health, name="health"),
    path("admin/", admin.site.urls),
]
