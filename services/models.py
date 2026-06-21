from django.db import models
from django.utils.text import slugify

class Service(models.Model):
    CATEGORY_CHOICES = [
        ('web_dev', 'Full Stack Web Development'),
        ('design', 'Graphic Design Services'),
        ('tax', 'US Tax Return Services'),
    ]
    
    title = models.CharField(max_length=150)
    slug = models.SlugField(max_length=150, unique=True, help_text="SEO-friendly URL slug (auto-generated if left blank)")
    icon = models.CharField(max_length=50, default="bi-laptop", help_text="Bootstrap Icon class (e.g. bi-laptop, bi-palette, bi-file-earmark-medical)")
    image = models.ImageField(upload_to='services/', blank=True, null=True, help_text="Banner/Main image for service detail page")
    short_description = models.TextField(help_text="Brief summary shown on service cards")
    full_description = models.TextField(help_text="Detailed description of the service (HTML or markdown allowed)")
    technologies_used = models.CharField(max_length=255, blank=True, null=True, help_text="Comma-separated technologies (e.g. Django, MySQL, React, Photoshop)")
    starting_price = models.DecimalField(max_digits=10, decimal_places=2, help_text="Starting price in USD")
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='web_dev')
    display_order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['display_order', 'title']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_tech_list(self):
        if self.technologies_used:
            return [t.strip() for t in self.technologies_used.split(',') if t.strip()]
        return []

    def __str__(self):
        return self.title


class ServiceFeature(models.Model):
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='features')
    feature_text = models.CharField(max_length=255)
    display_order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['display_order']

    def __str__(self):
        return f"{self.service.title} - {self.feature_text}"
