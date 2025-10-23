from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.db.models import Q
from .models import Contact
from .forms import ContactForm, ContactSearchForm


class ContactListView(LoginRequiredMixin, ListView):
    """Vue pour lister les contacts avec recherche et filtrage"""
    model = Contact
    template_name = 'contacts/contact_list.html'
    context_object_name = 'contacts'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = Contact.objects.filter(user=self.request.user)
        
        # Recherche par nom ou email
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(
                Q(first_name__icontains=search) |
                Q(last_name__icontains=search) |
                Q(email__icontains=search)
            )
        
        # Filtrage par catégorie
        category = self.request.GET.get('category')
        if category:
            queryset = queryset.filter(category=category)
        
        return queryset.order_by('last_name', 'first_name')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_form'] = ContactSearchForm(self.request.GET)
        return context


class ContactDetailView(LoginRequiredMixin, DetailView):
    """Vue pour afficher les détails d'un contact"""
    model = Contact
    template_name = 'contacts/contact_detail.html'
    context_object_name = 'contact'
    
    def get_queryset(self):
        return Contact.objects.filter(user=self.request.user)


class ContactCreateView(LoginRequiredMixin, CreateView):
    """Vue pour créer un nouveau contact"""
    model = Contact
    form_class = ContactForm
    template_name = 'contacts/contact_form.html'
    success_url = reverse_lazy('contacts:list')
    
    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs
    
    def form_valid(self, form):
        messages.success(self.request, 'Contact créé avec succès !')
        return super().form_valid(form)


class ContactUpdateView(LoginRequiredMixin, UpdateView):
    """Vue pour modifier un contact existant"""
    model = Contact
    form_class = ContactForm
    template_name = 'contacts/contact_form.html'
    success_url = reverse_lazy('contacts:list')
    
    def get_queryset(self):
        return Contact.objects.filter(user=self.request.user)
    
    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs
    
    def form_valid(self, form):
        messages.success(self.request, 'Contact modifié avec succès !')
        return super().form_valid(form)


class ContactDeleteView(LoginRequiredMixin, DeleteView):
    """Vue pour supprimer un contact"""
    model = Contact
    template_name = 'contacts/contact_confirm_delete.html'
    success_url = reverse_lazy('contacts:list')
    
    def get_queryset(self):
        return Contact.objects.filter(user=self.request.user)
    
    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Contact supprimé avec succès !')
        return super().delete(request, *args, **kwargs)
