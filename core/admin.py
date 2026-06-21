from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from core.models import SiteSetting, TeamMember, Testimonial, FAQ, SEOSetting, PricingPackage


def activate_selected(modeladmin, request, queryset):
    queryset.update(is_active=True)
activate_selected.short_description = "Activate selected items"


def deactivate_selected(modeladmin, request, queryset):
    queryset.update(is_active=False)
deactivate_selected.short_description = "Deactivate selected items"


@admin.register(SiteSetting)
class SiteSettingAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'tagline', 'contact_email', 'phone_number', 'is_active', 'logo_preview')
    list_editable = ('is_active',)
    readonly_fields = ('logo_preview', 'favicon_preview', 'hero_preview', 'about_preview')
    search_fields = ('company_name', 'tagline', 'contact_email', 'phone_number', 'office_address')
    actions = [activate_selected, deactivate_selected]
    
    fieldsets = (
        ('Company Profile', {
            'fields': ('company_name', 'tagline', 'about_company', 'mission', 'vision', 'logo', 'logo_preview', 'favicon', 'favicon_preview')
        }),
        ('Contact Information', {
            'fields': ('contact_email', 'phone_number', 'whatsapp_number', 'office_address', 'business_hours')
        }),
        ('Map Location', {
            'fields': ('map_title', 'map_embed_url', 'map_link_url')
        }),
        ('Social Links', {
            'fields': ('facebook_url', 'twitter_url', 'linkedin_url', 'instagram_url')
        }),
        ('Hero Section Details', {
            'fields': ('hero_title', 'hero_subtitle', 'hero_bg_image', 'hero_preview', 'about_image', 'about_preview')
        }),
        ('Footer & Settings', {
            'fields': ('footer_text', 'is_active')
        }),
    )

    # Restrict creation to only 1 settings row to enforce singleton pattern
    def has_add_permission(self, request):
        if SiteSetting.objects.exists():
            return False
        return super().has_add_permission(request)

    def logo_preview(self, obj):
        if not obj:
            return "Save first"
        return image_preview(obj.logo, "Logo")
    logo_preview.short_description = "Logo Preview"

    def favicon_preview(self, obj):
        if not obj:
            return "Save first"
        return image_preview(obj.favicon, "Favicon")
    favicon_preview.short_description = "Favicon Preview"

    def hero_preview(self, obj):
        if not obj:
            return "Save first"
        return image_preview(obj.hero_bg_image, "Hero background", width=180, height=90)
    hero_preview.short_description = "Hero Preview"

    def about_preview(self, obj):
        if not obj:
            return "Save first"
        return image_preview(obj.about_image, "About image", width=180, height=90)
    about_preview.short_description = "About Image Preview"


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ('image_preview', 'name', 'designation', 'skills', 'display_order', 'is_active')
    list_editable = ('display_order', 'is_active')
    search_fields = ('name', 'designation', 'skills')
    list_filter = ('is_active', 'designation')
    actions = [activate_selected, deactivate_selected]
    readonly_fields = ('image_preview',)
    fieldsets = (
        ('Profile', {'fields': ('name', 'designation', 'photo', 'image_preview', 'bio', 'skills')}),
        ('Social Media', {'fields': ('facebook_url', 'twitter_url', 'linkedin_url')}),
        ('Publishing', {'fields': ('display_order', 'is_active')}),
    )

    def image_preview(self, obj):
        if not obj:
            return "Save first"
        if obj.photo:
            return format_html('<img src="{}" style="width: 45px; height:45px; border-radius: 50%; object-fit: cover;" />', obj.photo.url)
        return "No Photo"
    image_preview.short_description = "Photo"


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('client_photo_preview', 'client_name', 'client_company', 'rating_stars', 'rating', 'is_active')
    list_editable = ('is_active', 'rating')
    search_fields = ('client_name', 'client_company', 'message')
    list_filter = ('is_active', 'rating')
    actions = [activate_selected, deactivate_selected]
    readonly_fields = ('client_photo_preview',)

    def client_photo_preview(self, obj):
        if not obj:
            return "Save first"
        return image_preview(obj.client_photo, obj.client_name)
    client_photo_preview.short_description = "Photo"

    def rating_stars(self, obj):
        if not obj:
            return ""
        return "★" * obj.rating
    rating_stars.short_description = "Stars"


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ('question', 'category', 'display_order', 'is_active')
    list_editable = ('display_order', 'is_active')
    search_fields = ('question', 'answer')
    list_filter = ('category', 'is_active')
    actions = [activate_selected, deactivate_selected]
    list_per_page = 25


@admin.register(SEOSetting)
class SEOSettingAdmin(admin.ModelAdmin):
    list_display = ('page_name', 'meta_title', 'meta_description_short', 'og_preview')
    search_fields = ('page_name', 'meta_title', 'meta_description', 'meta_keywords')
    list_filter = ('page_name',)
    readonly_fields = ('og_preview',)
    fieldsets = (
        ('Page SEO', {'fields': ('page_name', 'meta_title', 'meta_description', 'meta_keywords')}),
        ('Social Sharing', {'fields': ('og_image', 'og_preview')}),
    )

    def meta_description_short(self, obj):
        if not obj:
            return ""
        return obj.meta_description[:90] + ("..." if len(obj.meta_description) > 90 else "")
    meta_description_short.short_description = "Meta Description"

    def og_preview(self, obj):
        if not obj:
            return "Save first"
        return image_preview(obj.og_image, "Open Graph image", width=120, height=70)
    og_preview.short_description = "OG Preview"


@admin.register(PricingPackage)
class PricingPackageAdmin(admin.ModelAdmin):
    list_display = ('package_name', 'service', 'price', 'duration', 'is_recommended', 'is_active')
    list_editable = ('is_recommended', 'is_active', 'price')
    list_filter = ('is_active', 'is_recommended', 'service')
    search_fields = ('package_name', 'features')
    actions = [activate_selected, deactivate_selected]
    fieldsets = (
        ('Package Details', {'fields': ('package_name', 'service', 'price', 'duration')}),
        ('Features', {'fields': ('features',)}),
        ('Publishing', {'fields': ('is_recommended', 'is_active')}),
    )


def image_preview(image_field, alt_text, width=70, height=70):
    if image_field:
        return format_html(
            '<img src="{}" alt="{}" style="width:{}px;height:{}px;object-fit:cover;border-radius:8px;border:1px solid #d9e2ec;" />',
            image_field.url,
            alt_text,
            width,
            height,
        )
    return format_html('<span style="color:#64748b;">No image</span>')
