from django.urls import path
from core.views import HomeView, AboutView, PricingView, FAQView

app_name = 'core'

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('about/', AboutView.as_view(), name='about'),
    path('pricing/', PricingView.as_view(), name='pricing'),
    path('faq/', FAQView.as_view(), name='faq'),
]
