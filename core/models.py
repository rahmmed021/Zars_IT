from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class SiteSetting(models.Model):
    company_name = models.CharField(max_length=100, default="Zars IT")
    logo = models.ImageField(upload_to='site/', blank=True, null=True, help_text="Company main logo")
    favicon = models.ImageField(upload_to='site/', blank=True, null=True, help_text="Browser favicon")
    tagline = models.CharField(max_length=255, blank=True, null=True, help_text="Company tagline")
    about_company = models.TextField(help_text="Detailed company description for about section")
    mission = models.TextField(blank=True, null=True, help_text="Company mission statement")
    vision = models.TextField(blank=True, null=True, help_text="Company vision statement")
    
    # Contact Info
    contact_email = models.EmailField()
    phone_number = models.CharField(max_length=30)
    whatsapp_number = models.CharField(max_length=30, blank=True, null=True)
    office_address = models.TextField()
    business_hours = models.CharField(max_length=150, default="Mon - Fri: 9:00 AM - 6:00 PM")
    map_title = models.CharField(max_length=150, blank=True, null=True, default="Zars IT Office")
    map_embed_url = models.URLField(
        blank=True,
        null=True,
        help_text="Paste a Google Maps embed URL, usually the value inside iframe src.",
    )
    map_link_url = models.URLField(
        blank=True,
        null=True,
        help_text="Optional public Google Maps link opened by the View on Map button.",
    )
    
    # Social Links
    facebook_url = models.URLField(blank=True, null=True)
    twitter_url = models.URLField(blank=True, null=True)
    linkedin_url = models.URLField(blank=True, null=True)
    instagram_url = models.URLField(blank=True, null=True)
    
    # Footer
    footer_text = models.CharField(max_length=255, default="(c) 2026 Zars IT. All rights reserved.")
    
    # Hero Section
    hero_title = models.CharField(max_length=255, default="Smart Digital Solutions for Business Growth")
    hero_subtitle = models.TextField(default="We provide top-notch web development, graphic design, and tax return solutions.")
    hero_bg_image = models.ImageField(upload_to='site/', blank=True, null=True)
    
    # Section Images
    about_image = models.ImageField(upload_to='site/', blank=True, null=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Site Setting"
        verbose_name_plural = "Site Settings"

    def __str__(self):
        return f"{self.company_name} Settings"


class TeamMember(models.Model):
    name = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='team/', blank=True, null=True)
    bio = models.TextField(blank=True, null=True)
    skills = models.CharField(max_length=255, help_text="Comma-separated skills (e.g. Python, UI/UX, Django)")
    
    # Social Links
    facebook_url = models.URLField(blank=True, null=True)
    twitter_url = models.URLField(blank=True, null=True)
    linkedin_url = models.URLField(blank=True, null=True)
    
    display_order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['display_order', 'name']

    def get_skills_list(self):
        if self.skills:
            return [s.strip() for s in self.skills.split(',') if s.strip()]
        return []

    def __str__(self):
        return f"{self.name} - {self.designation}"


class Testimonial(models.Model):
    client_name = models.CharField(max_length=100)
    client_company = models.CharField(max_length=100, blank=True, null=True)
    client_photo = models.ImageField(upload_to='testimonials/', blank=True, null=True)
    message = models.TextField()
    rating = models.IntegerField(default=5, validators=[MinValueValidator(1), MaxValueValidator(5)])
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.client_name} ({self.client_company or 'Individual'})"


class FAQ(models.Model):
    CATEGORY_CHOICES = [
        ('general', 'General'),
        ('web_dev', 'Web Development'),
        ('design', 'Graphic Design'),
        ('tax', 'US Tax Returns'),
    ]
    question = models.CharField(max_length=255)
    answer = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='general')
    display_order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['display_order', 'question']
        verbose_name = "FAQ"
        verbose_name_plural = "FAQs"

    def __str__(self):
        return self.question


class SEOSetting(models.Model):
    PAGE_CHOICES = [
        ('home', 'Home Page'),
        ('about', 'About Us Page'),
        ('services', 'Services Page'),
        ('portfolio', 'Portfolio Page'),
        ('blog', 'Blog Page'),
        ('pricing', 'Pricing Page'),
        ('faq', 'FAQ Page'),
        ('contact', 'Contact Page'),
        ('quote', 'Quote Request Page'),
    ]
    page_name = models.CharField(max_length=20, choices=PAGE_CHOICES, unique=True)
    meta_title = models.CharField(max_length=100, help_text="SEO title tag")
    meta_description = models.TextField(help_text="SEO meta description")
    meta_keywords = models.CharField(max_length=255, help_text="Comma-separated keywords")
    og_image = models.ImageField(upload_to='seo/', blank=True, null=True, help_text="Open Graph Social Preview Image")

    class Meta:
        verbose_name = "SEO Setting"
        verbose_name_plural = "SEO Settings"

    def __str__(self):
        return dict(self.PAGE_CHOICES).get(self.page_name, self.page_name)


class PricingPackage(models.Model):
    package_name = models.CharField(max_length=100)
    # Using lazy relation to avoid circular dependency
    service = models.ForeignKey('services.Service', on_delete=models.SET_NULL, null=True, blank=True, related_name='pricing_packages')
    price = models.DecimalField(max_digits=10, decimal_places=2, help_text="Price in USD")
    duration = models.CharField(max_length=50, default="One-Time", help_text="e.g. Monthly, One-Time, Yearly")
    features = models.TextField(help_text="Enter features, one per line")
    is_recommended = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    def get_features_list(self):
        return [f.strip() for f in self.features.split('\n') if f.strip()]

    def __str__(self):
        return f"{self.package_name} - ${self.price}/{self.duration}"
