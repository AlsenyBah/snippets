from django.urls import path
from . import views

app_name = 'snippets'

urlpatterns = [
    path('', views.home_view, name='home'),
    path('snippets/', views.SnippetListView.as_view(), name='snippet_list'),
    path('snippets/<int:pk>/', views.SnippetDetailView.as_view(), name='snippet_detail'),
]