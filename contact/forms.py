from django import forms
from contact.models import ContactMessage, QuoteRequest
from services.models import Service

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'service_interested', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control contact-form-control', 'placeholder': 'YOUR NAME'}),
            'email': forms.EmailInput(attrs={'class': 'form-control contact-form-control', 'placeholder': 'EMAIL'}),
            'phone': forms.TextInput(attrs={'class': 'form-control contact-form-control', 'placeholder': 'CONTACT NO'}),
            'service_interested': forms.Select(attrs={'class': 'form-select contact-form-control'}),
            'subject': forms.TextInput(attrs={'class': 'form-control contact-form-control', 'placeholder': 'SUBJECT'}),
            'message': forms.Textarea(attrs={'class': 'form-control contact-form-control', 'rows': 4, 'placeholder': 'MESSAGE'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Only show active services in choice dropdown
        self.fields['service_interested'].queryset = Service.objects.filter(is_active=True)
        self.fields['service_interested'].empty_label = "Select Service (Optional)"
        self.fields['service_interested'].required = False
        self.fields['phone'].required = False


class QuoteRequestForm(forms.ModelForm):
    preferred_deadline = forms.DateField(
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        required=False,
        help_text="Preferred completion date"
    )

    class Meta:
        model = QuoteRequest
        fields = ['name', 'email', 'phone', 'company_name', 'service_required', 'estimated_budget', 'project_details', 'preferred_deadline']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your Full Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Your Email Address'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your Phone Number'}),
            'company_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Company Name (Optional)'}),
            'service_required': forms.Select(attrs={'class': 'form-select'}),
            'estimated_budget': forms.Select(attrs={'class': 'form-select'}),
            'project_details': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Please provide details about your project, requirements, and scope...'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Only show active services
        self.fields['service_required'].queryset = Service.objects.filter(is_active=True)
        self.fields['service_required'].empty_label = "Select Service Required"
        self.fields['service_required'].required = True
        self.fields['phone'].required = False
