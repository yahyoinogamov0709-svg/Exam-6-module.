from django.urls import path
from .views import home, course_detail

urlpatterns = [
    path('', home, name='home'),
    path('course/<slug:slug>/', course_detail, name='course_detail'),
]
