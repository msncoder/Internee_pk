# ============================================
# FILE: main/views.py
# ============================================

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Internship, Application, Contact
from .forms import ApplicationForm, ContactForm

def index(request):
    featured_internships = Internship.objects.filter(is_active=True)[:6]
    return render(request, 'main/index.html', {
        'featured_internships': featured_internships
    })

def internships(request):
    category = request.GET.get('category')
    level = request.GET.get('level')
    
    internships_list = Internship.objects.filter(is_active=True)
    
    if category:
        internships_list = internships_list.filter(category=category)
    if level:
        internships_list = internships_list.filter(level=level)
    
    return render(request, 'main/internships.html', {
        'internships': internships_list
    })

def internship_detail(request, pk):
    internship = get_object_or_404(Internship, pk=pk)
    
    if request.method == 'POST':
        form = ApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            application = form.save(commit=False)
            application.internship = internship
            application.save()
            messages.success(request, 'Application submitted successfully!')
            return redirect('internship_detail', pk=pk)
    else:
        form = ApplicationForm()
    
    return render(request, 'main/internship_detail.html', {
        'internship': internship,
        'form': form
    })

def about(request):
    return render(request, 'main/about.html')

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Message sent successfully!')
            return redirect('contact')
    else:
        form = ContactForm()
    
    return render(request, 'main/contact.html', {'form': form})
