from django.contrib import admin
from django.utils.html import format_html
from media_gallery.models import MediaImage


def activate_selected(modeladmin, request, queryset):
    queryset.update(is_active=True)
activate_selected.short_description = "Activate selected images"


def deactivate_selected(modeladmin, request, queryset):
    queryset.update(is_active=False)
deactivate_selected.short_description = "Deactivate selected images"


@admin.register(MediaImage)
class MediaImageAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'display_order', 'is_active', 'image_preview')
    list_editable = ('display_order', 'is_active')
    list_filter = ('category', 'is_active')
    search_fields = ('title', 'alt_text', 'caption')
    actions = [activate_selected, deactivate_selected]
    readonly_fields = ('image_preview_large',)
    save_on_top = True
    list_per_page = 30
    fieldsets = (
        ('Image File', {'fields': ('title', 'image_file', 'image_preview_large')}),
        ('Usage & SEO', {'fields': ('category', 'alt_text', 'caption')}),
        ('Publishing', {'fields': ('display_order', 'is_active')}),
    )

    def image_preview(self, obj):
        if not obj:
            return "Save first"
        if obj.image_file:
            return format_html('<img src="{}" style="max-width: 60px; max-height: 60px; object-fit: contain; border: 1px solid #ddd; border-radius: 4px;" />', obj.image_file.url)
        return "No Image"
    image_preview.short_description = "Preview"

    def image_preview_large(self, obj):
        if not obj:
            return "Save first"
        if obj.image_file:
            return format_html('<img src="{}" style="max-width: 360px; max-height: 220px; object-fit: cover; border: 1px solid #d9e2ec; border-radius: 8px;" />', obj.image_file.url)
        return "No Image"
    image_preview_large.short_description = "Large Preview"
