from django.shortcuts import render
from .models import Contact

from django.shortcuts import render
from .models import Project, Skill, Category

def home(request):
    projects = Project.objects.all()
    skills = Skill.objects.all()
    categories = Category.objects.all()

    return render(request, 'index.html', {
        'projects': projects,
        'skills': skills,
        'categories': categories
    })
