from django.contrib import admin
from django.urls import reverse
from django.utils.html import format_html
from services.models import Service, ServiceFeature


def activate_selected(modeladmin, request, queryset):
    queryset.update(is_active=True)
activate_selected.short_description = "Activate selected items"


def deactivate_selected(modeladmin, request, queryset):
    queryset.update(is_active=False)
deactivate_selected.short_description = "Deactivate selected items"


class ServiceFeatureInline(admin.TabularInline):
    model = ServiceFeature
    extra = 1
    fields = ('feature_text', 'display_order', 'is_active')
    ordering = ('display_order',)

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('image_preview', 'title', 'category', 'starting_price', 'display_order', 'is_active', 'public_link')
    list_editable = ('display_order', 'is_active', 'starting_price')
    list_filter = ('category', 'is_active')
    search_fields = ('title', 'short_description', 'full_description', 'technologies_used')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ServiceFeatureInline]
    actions = [activate_selected, deactivate_selected]
    readonly_fields = ('image_preview', 'public_link')
    save_on_top = True
    list_per_page = 25
    fieldsets = (
        ('Service Identity', {'fields': ('title', 'slug', 'category', 'icon')}),
        ('Images', {'fields': ('image', 'image_preview')}),
        ('Content', {'fields': ('short_description', 'full_description', 'technologies_used')}),
        ('Pricing & Publishing', {'fields': ('starting_price', 'display_order', 'is_active', 'public_link')}),
    )

    def image_preview(self, obj):
        if not obj:
            return "Save first"
        if obj.image:
            return format_html(
                '<img src="{}" style="width:90px;height:58px;object-fit:cover;border-radius:8px;border:1px solid #d9e2ec;" />',
                obj.image.url,
            )
        return "No image"
    image_preview.short_description = "Image"

    def public_link(self, obj):
        if not obj or not obj.pk or not obj.slug:
            return "Save first"
        url = reverse('services:detail', args=[obj.slug])
        return format_html('<a href="{}" target="_blank">View public page</a>', url)
    public_link.short_description = "Public Page"
