from django.urls import path
from contact.views import ContactView, QuoteRequestView

app_name = 'contact'

urlpatterns = [
    path('', ContactView.as_view(), name='contact'),
    path('quote/', QuoteRequestView.as_view(), name='quote'),
]
