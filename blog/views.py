from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView
from blog.models import BlogPost, BlogCategory
from core.models import SEOSetting

class BlogListView(ListView):
    model = BlogPost
    template_name = 'blog/list.html'
    context_object_name = 'posts'
    paginate_by = 6

    def get_queryset(self):
        queryset = BlogPost.objects.filter(is_active=True).order_by('-published_date')
        
        # Filter by category if category_slug is in query parameters
        category_slug = self.request.GET.get('category')
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
            
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Load global SEO settings for Blog page
        context['seo'] = SEOSetting.objects.filter(page_name='blog').first()
        
        # Fetch categories and recent posts for sidebar
        context['categories'] = BlogCategory.objects.filter(is_active=True)
        context['recent_posts'] = BlogPost.objects.filter(is_active=True).order_by('-published_date')[:4]
        context['selected_category'] = self.request.GET.get('category', '')
        
        return context


class BlogDetailView(DetailView):
    model = BlogPost
    template_name = 'blog/detail.html'
    context_object_name = 'post'
    slug_url_kwarg = 'slug'

    def get_queryset(self):
        return BlogPost.objects.filter(is_active=True)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        post = self.get_object()
        
        # Fetch categories and recent posts for sidebar
        context['categories'] = BlogCategory.objects.filter(is_active=True)
        context['recent_posts'] = BlogPost.objects.filter(is_active=True).exclude(id=post.id).order_by('-published_date')[:4]
        
        # Build dynamic SEO tags for the post page, fallback to post fields if custom SEO is blank
        context['seo'] = {
            'meta_title': post.seo_title if post.seo_title else f"{post.title} - Zars IT Blog",
            'meta_description': post.seo_description if post.seo_description else post.short_summary,
            'meta_keywords': f"{post.tags or 'IT Blog'}, Zars IT, {post.category.name if post.category else 'Insights'}",
            'og_image': post.featured_image if post.featured_image else None
        }
        return context
