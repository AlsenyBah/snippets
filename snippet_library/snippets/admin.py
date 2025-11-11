from django.contrib import admin
from .models import SnippetCode

@admin.register(SnippetCode)
class SnippetCodeAdmin(admin.ModelAdmin):
    list_display = ['title', 'language', 'difficulty', 'is_public', 'usage_count', 'created_at']
    list_filter = ['language', 'difficulty', 'is_public', 'created_at']
    search_fields = ['title', 'description', 'code']
    readonly_fields = ['created_at', 'updated_at', 'usage_count']
    
    fieldsets = (
        ('Informations générales', {
            'fields': ('title', 'description', 'language', 'difficulty')
        }),
        ('Code', {
            'fields': ('code', 'code_file')
        }),
        ('Statistiques', {
            'fields': ('is_public', 'usage_count', 'created_at', 'updated_at')
        }),
    )