from django.contrib import admin
from django.urls import reverse
from django.utils.html import format_html
from portfolio.models import Project, ProjectGallery


def activate_selected(modeladmin, request, queryset):
    queryset.update(is_active=True)
activate_selected.short_description = "Activate selected items"


def deactivate_selected(modeladmin, request, queryset):
    queryset.update(is_active=False)
deactivate_selected.short_description = "Deactivate selected items"


class ProjectGalleryInline(admin.TabularInline):
    model = ProjectGallery
    extra = 1
    fields = ('image', 'caption', 'display_order', 'is_active')
    ordering = ('display_order',)

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('image_preview', 'title', 'category', 'client_name', 'completion_date', 'is_active', 'public_link')
    list_editable = ('is_active',)
    list_filter = ('category', 'is_active', 'completion_date')
    search_fields = ('title', 'client_name', 'short_description', 'full_description', 'technologies_used')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ProjectGalleryInline]
    actions = [activate_selected, deactivate_selected]
    readonly_fields = ('image_preview', 'public_link')
    date_hierarchy = 'completion_date'
    save_on_top = True
    list_per_page = 25
    fieldsets = (
        ('Project Identity', {'fields': ('title', 'slug', 'category', 'client_name')}),
        ('Images', {'fields': ('main_image', 'image_preview')}),
        ('Content', {'fields': ('short_description', 'full_description', 'technologies_used')}),
        ('Links & Publishing', {'fields': ('project_url', 'completion_date', 'is_active', 'public_link')}),
    )

    def image_preview(self, obj):
        if not obj:
            return "Save first"
        if obj.main_image:
            return format_html(
                '<img src="{}" style="width:90px;height:58px;object-fit:cover;border-radius:8px;border:1px solid #d9e2ec;" />',
                obj.main_image.url,
            )
        return "No image"
    image_preview.short_description = "Image"

    def public_link(self, obj):
        if not obj or not obj.pk or not obj.slug:
            return "Save first"
        url = reverse('portfolio:detail', args=[obj.slug])
        return format_html('<a href="{}" target="_blank">View public page</a>', url)
    public_link.short_description = "Public Page"
