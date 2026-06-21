from django.db import models

class MediaImage(models.Model):
    CATEGORY_CHOICES = [
        ('hero', 'Homepage Hero Background'),
        ('about', 'About Section Image'),
        ('service_card', 'Service Cards Placeholder'),
        ('service_banner', 'Service Detail Banner'),
        ('blog', 'Blog Featured Image'),
        ('portfolio', 'Portfolio Project Image'),
        ('team', 'Team Member Photo'),
        ('testimonial', 'Client Testimonial Photo'),
        ('cta', 'CTA Background Image'),
        ('contact', 'Contact Page Banner'),
        ('general', 'General Site Image'),
    ]

    title = models.CharField(max_length=150)
    image_file = models.ImageField(upload_to='gallery/', help_text="Upload high-quality business friendly images")
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='general')
    alt_text = models.CharField(max_length=200, help_text="SEO alt text for the image")
    caption = models.CharField(max_length=255, blank=True, null=True, help_text="Optional image caption")
    display_order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['category', 'display_order', 'title']
        verbose_name = "Media Image"
        verbose_name_plural = "Media Images"

    def __str__(self):
        return f"{self.title} ({self.get_category_display()})"
