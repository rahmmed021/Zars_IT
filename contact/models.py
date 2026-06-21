from django.db import models

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    service_interested = models.ForeignKey(
        'services.Service', 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='contact_messages'
    )
    subject = models.CharField(max_length=200)
    message = models.TextField()
    submitted_date = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-submitted_date']
        verbose_name = "Contact Message"
        verbose_name_plural = "Contact Messages"

    def __str__(self):
        return f"Message from {self.name} - {self.subject}"


class QuoteRequest(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    BUDGET_CHOICES = [
        ('under_1k', 'Under $1,000'),
        ('1k_to_5k', '$1,000 - $5,000'),
        ('5k_to_10k', '$5,000 - $10,000'),
        ('10k_plus', '$10,000+'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    company_name = models.CharField(max_length=150, blank=True, null=True)
    service_required = models.ForeignKey(
        'services.Service', 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='quote_requests'
    )
    estimated_budget = models.CharField(max_length=20, choices=BUDGET_CHOICES, default='under_1k')
    project_details = models.TextField()
    preferred_deadline = models.DateField(blank=True, null=True)
    submitted_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    class Meta:
        ordering = ['-submitted_date']
        verbose_name = "Quote Request"
        verbose_name_plural = "Quote Requests"

    def __str__(self):
        return f"Quote Request from {self.name} ({self.company_name or 'Individual'})"
