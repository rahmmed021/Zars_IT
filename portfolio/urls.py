from django.urls import path
from portfolio.views import ProjectListView, ProjectDetailView

app_name = 'portfolio'

urlpatterns = [
    path('', ProjectListView.as_view(), name='list'),
    path('<slug:slug>/', ProjectDetailView.as_view(), name='detail'),
]
