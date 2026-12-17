from django.http import HttpResponse
from django.http import FileResponse, Http404
from django.views.decorators.http import require_GET
from core.models import SiteSettings

def robots_txt(request):
    sitemap_url = request.build_absolute_uri('/sitemap.xml')

    lines = [
        "User-Agent: *",
        "Allow: /",
        "Disallow: /admin/",
        "Disallow: /dashboard/",
        f"Sitemap: {sitemap_url}"
#        "Sitemap: https://yourdomain.ru/sitemap.xml"
    ]
    return HttpResponse("\n".join(lines), content_type="text/plain")




@require_GET
def yandex_feed(request):
    settings_obj = SiteSettings.load()

    if not settings_obj.is_active or not settings_obj.file:
        raise Http404("Фид не настроен")

    try:
        file_handle = settings_obj.file.open("rb")
    except FileNotFoundError:
        raise Http404("Файл фида отсутствует")

    response = FileResponse(
        file_handle,
        as_attachment=False,
        content_type="application/xml",
    )
    response["Cache-Control"] = "no-cache, must-revalidate"
    return response

