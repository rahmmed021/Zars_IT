from core.models import SiteSetting
from services.models import Service
from media_gallery.models import MediaImage

def global_settings(request):
    # Try to get the site settings, or return None/fallback dictionary if not configured
    try:
        setting = SiteSetting.objects.filter(is_active=True).first()
        if not setting:
            setting = SiteSetting.objects.first()
    except Exception:
        setting = None

    # Get active services for header dropdown/footer links
    try:
        active_services = Service.objects.filter(is_active=True).order_by('display_order')
    except Exception:
        active_services = []

    try:
        media_images = {}
        for image in MediaImage.objects.filter(is_active=True).order_by('category', 'display_order'):
            media_images.setdefault(image.category, image)
    except Exception:
        media_images = {}

    return {
        'site_setting': setting,
        'global_services': active_services,
        'global_media': media_images,
    }
