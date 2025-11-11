from django.db import models
from django.urls import reverse

class SnippetCode(models.Model):
    # 1. CharField
    title = models.CharField(max_length=200, verbose_name="Titre")
    
    # 2. TextField
    code = models.TextField(verbose_name="Code")
    
    # 3. TextField avec blank=True
    description = models.TextField(blank=True, verbose_name="Description")
    
    # 4. CharField avec choix
    LANGUAGE_CHOICES = [
        ('python', 'Python'),
        ('javascript', 'JavaScript'),
        ('html', 'HTML'),
        ('css', 'CSS'),
        ('django', 'Django'),
        ('sql', 'SQL'),
        ('bash', 'Bash'),
        ('java', 'Java'),
    ]
    language = models.CharField(
        max_length=20, 
        choices=LANGUAGE_CHOICES, 
        default='python',
        verbose_name="Langage"
    )
    
    # 5. DateTimeField
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Créé le")
    
    # 6. DateTimeField avec auto_now
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Modifié le")
    
    # 7. BooleanField
    is_public = models.BooleanField(default=True, verbose_name="Public")
    
    # 8. IntegerField avec choix
    DIFFICULTY_CHOICES = [
        (1, 'Débutant'),
        (2, 'Intermédiaire'),
        (3, 'Avancé'),
        (4, 'Expert'),
    ]
    difficulty = models.IntegerField(
        choices=DIFFICULTY_CHOICES, 
        default=1,
        verbose_name="Difficulté"
    )
    
    # 9. PositiveIntegerField
    usage_count = models.PositiveIntegerField(default=0, verbose_name="Utilisations")
    
    # 10. FileField (pour sauvegarder des fichiers de code)
    code_file = models.FileField(
        upload_to='snippets/files/', 
        blank=True, 
        null=True,
        verbose_name="Fichier de code"
    )
    
    class Meta:
        verbose_name = "Snippet de code"
        verbose_name_plural = "Snippets de code"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.title} ({self.language})"
    
    def get_absolute_url(self):
        return reverse('snippet_detail', args=[str(self.id)])
    
    def increment_usage(self):
        """Incrémente le compteur d'utilisation"""
        self.usage_count += 1
        self.save()