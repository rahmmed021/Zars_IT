from django.db import models
from django.utils.text import slugify
from django.utils import timezone

class BlogCategory(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True, help_text="SEO-friendly URL slug (auto-generated if left blank)")
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Blog Category"
        verbose_name_plural = "Blog Categories"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class BlogPost(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, help_text="SEO-friendly URL slug (auto-generated if left blank)")
    featured_image = models.ImageField(upload_to='blog/', blank=True, null=True)
    category = models.ForeignKey(BlogCategory, on_delete=models.SET_NULL, null=True, related_name='posts')
    author_name = models.CharField(max_length=100, default="Zars IT Team")
    short_summary = models.TextField(help_text="Short description shown on blog grid cards")
    full_content = models.TextField(help_text="Full post content (HTML or markdown allowed)")
    tags = models.CharField(max_length=255, blank=True, null=True, help_text="Comma-separated tags (e.g. Tax, WebDev, Design)")
    published_date = models.DateTimeField(default=timezone.now)
    is_active = models.BooleanField(default=True)
    
    # SEO Settings specific to post
    seo_title = models.CharField(max_length=100, blank=True, null=True, help_text="Custom title for SEO tag")
    seo_description = models.TextField(blank=True, null=True, help_text="Custom meta description for SEO")

    class Meta:
        ordering = ['-published_date']
        verbose_name = "Blog Post"
        verbose_name_plural = "Blog Posts"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_tags_list(self):
        if self.tags:
            return [t.strip() for t in self.tags.split(',') if t.strip()]
        return []

    def __str__(self):
        return self.title
