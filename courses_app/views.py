from django.shortcuts import render, get_object_or_404
from .models import Course, Category

def home(request):
    categories = Category.objects.all()
    courses = Course.objects.filter(published=True)[:12]
    return render(request, 'home.html', {'categories':categories, 'courses':courses})

def course_detail(request, slug):
    course = get_object_or_404(Course, slug=slug)
    return render(request, 'course_detail.html', {'course':course})
