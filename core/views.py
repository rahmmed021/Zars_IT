from django.shortcuts import render
from django.views.generic import TemplateView
from core.models import SiteSetting, TeamMember, Testimonial, FAQ, SEOSetting, PricingPackage
from services.models import Service
from blog.models import BlogPost
from portfolio.models import Project

class HomeView(TemplateView):
    template_name = 'core/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Load SEO settings for Home page
        context['seo'] = SEOSetting.objects.filter(page_name='home').first()
        
        # Fetch active data for homepage display
        context['services'] = Service.objects.filter(is_active=True).order_by('display_order')[:6]
        context['projects'] = Project.objects.filter(is_active=True).order_by('-completion_date')[:3]
        context['posts'] = BlogPost.objects.filter(is_active=True).order_by('-published_date')[:3]
        context['testimonials'] = Testimonial.objects.filter(is_active=True)
        context['team'] = TeamMember.objects.filter(is_active=True).order_by('display_order')[:4]
        context['faqs'] = FAQ.objects.filter(is_active=True).order_by('display_order')[:5]
        context['pricing_packages'] = PricingPackage.objects.filter(is_active=True).order_by('price')[:3]
        
        return context


class AboutView(TemplateView):
    template_name = 'core/about.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['seo'] = SEOSetting.objects.filter(page_name='about').first()
        context['team'] = TeamMember.objects.filter(is_active=True).order_by('display_order')
        return context


class PricingView(TemplateView):
    template_name = 'core/pricing.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['seo'] = SEOSetting.objects.filter(page_name='pricing').first()
        context['packages'] = PricingPackage.objects.filter(is_active=True).order_by('price')
        return context


class FAQView(TemplateView):
    template_name = 'core/faq.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['seo'] = SEOSetting.objects.filter(page_name='faq').first()
        
        # Group FAQs by category for easier browsing
        context['faqs'] = FAQ.objects.filter(is_active=True).order_by('category', 'display_order')
        return context
