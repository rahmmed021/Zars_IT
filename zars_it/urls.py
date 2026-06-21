from django.contrib import admin
from django.shortcuts import redirect
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

admin.site.site_header = "Zars IT Admin CMS"
admin.site.site_title = "Zars IT Admin"
admin.site.index_title = "Website Content Management"

urlpatterns = [
    path('admin/home/', lambda request: redirect('/admin/')),
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('services/', include('services.urls')),
    path('blog/', include('blog.urls')),
    path('portfolio/', include('portfolio.urls')),
    path('contact/', include('contact.urls')),
]

# Serve static and uploaded media files while running the Django development server.
# On live Namecheap hosting, Apache should serve /static/ and /media/ from public_html.
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
