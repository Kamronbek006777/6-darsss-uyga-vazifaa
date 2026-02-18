from django.shortcuts import render

# Create your views here.

from .models import *


def home(request):

    context = {
        "categories":ServiceCategory.objects.all(),
        "mechanics":Mechanic.objects.all(),
        "services":Service.objects.all()
    }


    return render(request,"app/index.html",context)


def category_services(request, category_id):
    category = ServiceCategory.objects.get(id=category_id)
    services = Service.objects.filter(category=category, is_available=True)
    context = {
        "categories": category,
        "services": services,
    }
    return render(request, "app/index.html", context)


