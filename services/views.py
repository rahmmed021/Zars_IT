from django.views.generic import ListView, DetailView
from services.models import Service
from core.models import SEOSetting

class ServiceListView(ListView):
    model = Service
    template_name = 'services/list.html'
    context_object_name = 'services'

    def get_queryset(self):
        return Service.objects.filter(is_active=True).order_by('display_order')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Fetch SEO setting for Services list page
        context['seo'] = SEOSetting.objects.filter(page_name='services').first()
        return context


class ServiceDetailView(DetailView):
    model = Service
    template_name = 'services/detail.html'
    context_object_name = 'service'
    slug_url_kwarg = 'slug'

    def get_queryset(self):
        return Service.objects.filter(is_active=True)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        service = self.get_object()
        
        # Inject features inline
        context['features'] = service.features.filter(is_active=True).order_by('display_order')
        
        # Inject associated packages if available
        context['packages'] = service.pricing_packages.filter(is_active=True).order_by('price')
        
        # Create a dynamic SEO object based on this specific service
        context['seo'] = {
            'meta_title': f"{service.title} - Zars IT",
            'meta_description': service.short_description,
            'meta_keywords': f"{service.title}, {service.get_category_display()}, Zars IT Services",
            'og_image': service.image if service.image else None
        }
        return context
