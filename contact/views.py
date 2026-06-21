from django.shortcuts import render, redirect
from django.views.generic import FormView
from django.contrib import messages
from contact.forms import ContactForm, QuoteRequestForm
from core.models import SEOSetting

class ContactView(FormView):
    template_name = 'contact/contact.html'
    form_class = ContactForm
    success_url = '/contact/'

    def get_initial(self):
        initial = super().get_initial()
        service_id = self.request.GET.get('service')
        if service_id:
            initial['service_interested'] = service_id
        return initial

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Load global SEO settings for Contact page
        context['seo'] = SEOSetting.objects.filter(page_name='contact').first()
        return context

    def form_valid(self, form):
        # Save message to database
        form.save()
        messages.success(self.request, "Thank you! Your contact message has been sent successfully. We will get back to you shortly.")
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, "Please correct the errors in the form below and try again.")
        return super().form_invalid(form)


class QuoteRequestView(FormView):
    template_name = 'contact/quote.html'
    form_class = QuoteRequestForm
    success_url = '/contact/quote/'

    def get_initial(self):
        initial = super().get_initial()
        service_id = self.request.GET.get('service')
        if service_id:
            initial['service_required'] = service_id
        return initial

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Load global SEO settings for Quote request page
        context['seo'] = SEOSetting.objects.filter(page_name='quote').first()
        return context

    def form_valid(self, form):
        # Save request to database
        form.save()
        messages.success(self.request, "Thank you! Your quote request has been received. Our team will review it and contact you soon.")
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, "Please correct the errors in the form below and try again.")
        return super().form_invalid(form)
