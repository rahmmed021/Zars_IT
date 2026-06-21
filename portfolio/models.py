from django.db import models
from django.utils.text import slugify

class Project(models.Model):
    CATEGORY_CHOICES = [
        ('web_dev', 'Web Development'),
        ('design', 'Graphic Design'),
        ('tax', 'US Tax Return'),
    ]

    title = models.CharField(max_length=150)
    slug = models.SlugField(max_length=150, unique=True, help_text="SEO-friendly URL slug (auto-generated if left blank)")
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='web_dev')
    client_name = models.CharField(max_length=100, blank=True, null=True)
    main_image = models.ImageField(upload_to='portfolio/', help_text="Main thumbnail and landing image")
    short_description = models.TextField(help_text="Brief description shown on project cards")
    full_description = models.TextField(help_text="Detailed description of the project and solutions delivered")
    technologies_used = models.CharField(max_length=255, blank=True, null=True, help_text="Comma-separated technologies used (e.g. Django, Tailwind, MySQL)")
    project_url = models.URLField(blank=True, null=True, help_text="Link to live project (if applicable)")
    completion_date = models.DateField(blank=True, null=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-completion_date', 'title']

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


class ProjectGallery(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='gallery')
    image = models.ImageField(upload_to='portfolio/gallery/')
    caption = models.CharField(max_length=200, blank=True, null=True)
    display_order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['display_order']
        verbose_name = "Project Gallery Image"
        verbose_name_plural = "Project Gallery Images"

    def __str__(self):
        return f"{self.project.title} - Image #{self.id}"
