from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView
from .models import SnippetCode

class SnippetListView(ListView):
    model = SnippetCode
    template_name = 'snippets/snippet_list.html'
    context_object_name = 'snippets'
    
    def get_queryset(self):
        queryset = SnippetCode.objects.filter(is_public=True)
        
        # Filtre par langage
        language = self.request.GET.get('language')
        if language:
            queryset = queryset.filter(language=language)
            
        # Filtre par difficulté
        difficulty = self.request.GET.get('difficulty')
        if difficulty:
            queryset = queryset.filter(difficulty=difficulty)
            
        return queryset.order_by('-created_at')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['languages'] = SnippetCode.LANGUAGE_CHOICES
        context['difficulties'] = SnippetCode.DIFFICULTY_CHOICES
        return context

class SnippetDetailView(DetailView):
    model = SnippetCode
    template_name = 'snippets/snippet_detail.html'
    context_object_name = 'snippet'
    
    def get_object(self):
        obj = super().get_object()
        obj.increment_usage()  # Incrémente le compteur à chaque vue ou visite
        return obj

def home_view(request):
    """Vue d'accueil avec statistiques"""
    total_snippets = SnippetCode.objects.filter(is_public=True).count()
    popular_snippets = SnippetCode.objects.filter(is_public=True).order_by('-usage_count')[:5]
    
    context = {
        'total_snippets': total_snippets,
        'popular_snippets': popular_snippets,
    }
    return render(request, 'snippets/home.html', context)