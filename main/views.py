from django.core.handlers.wsgi import WSGIRequest
from django.shortcuts import render

from .models import HeroSlider



def index(request: WSGIRequest):
    sliders = HeroSlider.objects.filter(published=True)
    context = {
        "title": "Alibaba",
        "sliders": sliders,
    }
    return render(request, 'index.html', context)