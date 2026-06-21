from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView
from portfolio.models import Project
from core.models import SEOSetting

class ProjectListView(ListView):
    model = Project
    template_name = 'portfolio/list.html'
    context_object_name = 'projects'

    def get_queryset(self):
        queryset = Project.objects.filter(is_active=True).order_by('-completion_date')
        category = self.request.GET.get('category')
        if category:
            queryset = queryset.filter(category=category)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Load global SEO settings for Portfolio page
        context['seo'] = SEOSetting.objects.filter(page_name='portfolio').first()
        
        # Unique categories list
        context['categories'] = Project.CATEGORY_CHOICES
        context['selected_category'] = self.request.GET.get('category', '')
        
        return context


class ProjectDetailView(DetailView):
    model = Project
    template_name = 'portfolio/detail.html'
    context_object_name = 'project'
    slug_url_kwarg = 'slug'

    def get_queryset(self):
        return Project.objects.filter(is_active=True)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        project = self.get_object()
        
        # Load active project gallery images
        context['gallery'] = project.gallery.filter(is_active=True).order_by('display_order')
        
        # Build dynamic SEO settings
        context['seo'] = {
            'meta_title': f"{project.title} - Zars IT Portfolio",
            'meta_description': project.short_description,
            'meta_keywords': f"{project.title}, {project.get_category_display()}, Zars IT Portfolio",
            'og_image': project.main_image if project.main_image else None
        }
        return context
