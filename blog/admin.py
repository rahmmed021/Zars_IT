from django.contrib import admin
from django.urls import reverse
from django.utils.html import format_html
from blog.models import BlogCategory, BlogPost


def activate_selected(modeladmin, request, queryset):
    queryset.update(is_active=True)
activate_selected.short_description = "Activate selected items"


def deactivate_selected(modeladmin, request, queryset):
    queryset.update(is_active=False)
deactivate_selected.short_description = "Deactivate selected items"


@admin.register(BlogCategory)
class BlogCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'post_count', 'is_active')
    list_editable = ('is_active',)
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)
    actions = [activate_selected, deactivate_selected]

    def post_count(self, obj):
        return obj.posts.count()
    post_count.short_description = "Posts"


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('image_preview', 'title', 'category', 'author_name', 'published_date', 'is_active', 'public_link')
    list_editable = ('is_active',)
    list_filter = ('category', 'is_active', 'published_date')
    search_fields = ('title', 'short_summary', 'full_content', 'tags', 'author_name')
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'published_date'
    actions = [activate_selected, deactivate_selected]
    readonly_fields = ('image_preview', 'public_link')
    save_on_top = True
    list_per_page = 25
    
    fieldsets = (
        ('Article Content', {
            'fields': ('title', 'slug', 'category', 'author_name', 'featured_image', 'image_preview', 'short_summary', 'full_content', 'tags', 'published_date', 'is_active', 'public_link')
        }),
        ('SEO Metadata', {
            'fields': ('seo_title', 'seo_description')
        }),
    )

    def image_preview(self, obj):
        if not obj:
            return "Save first"
        if obj.featured_image:
            return format_html(
                '<img src="{}" style="width:90px;height:58px;object-fit:cover;border-radius:8px;border:1px solid #d9e2ec;" />',
                obj.featured_image.url,
            )
        return "No image"
    image_preview.short_description = "Image"

    def public_link(self, obj):
        if not obj or not obj.pk or not obj.slug:
            return "Save first"
        url = reverse('blog:detail', args=[obj.slug])
        return format_html('<a href="{}" target="_blank">View public page</a>', url)
    public_link.short_description = "Public Page"
