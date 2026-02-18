from django.contrib import admin
from django.urls import path

from .views import *

urlpatterns = [
    path('admin/', admin.site.urls),
       path("",home,name="home"),
        path('services/category/<int:category_id>/', category_services, name='category_services'), 

]
