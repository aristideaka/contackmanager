from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse


class Contact(models.Model):
    """Modèle pour gérer les contacts"""
    CATEGORY_CHOICES = [
        ('family', 'Famille'),
        ('friend', 'Ami'),
        ('work', 'Travail'),
        ('other', 'Autre'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='contacts')
    first_name = models.CharField(max_length=100, verbose_name='Prénom')
    last_name = models.CharField(max_length=100, verbose_name='Nom')
    email = models.EmailField(blank=True, null=True, verbose_name='Email')
    phone = models.CharField(max_length=20, blank=True, null=True, verbose_name='Téléphone')
    address = models.TextField(blank=True, null=True, verbose_name='Adresse')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='other', verbose_name='Catégorie')
    notes = models.TextField(blank=True, null=True, verbose_name='Notes')
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name='Photo')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Créé le')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Modifié le')
    
    class Meta:
        ordering = ['last_name', 'first_name']
        verbose_name = 'Contact'
        verbose_name_plural = 'Contacts'
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
    def get_absolute_url(self):
        return reverse('contacts:detail', kwargs={'pk': self.pk})
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"
