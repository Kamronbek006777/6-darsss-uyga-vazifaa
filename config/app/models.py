from django.db import models

# Create your models here.


class ServiceCategory(models.Model):
    name = models.CharField(max_length=255)
    description = models.CharField(max_length=255)

    def __str__(self):
        return self.name
    

class  Mechanic(models.Model):
    full_name = models.CharField(max_length=255)
    experience_year = models.DateField()
    phone = models.CharField(max_length=13)
    image = models.ImageField(upload_to="images/")
    is_active = models.BooleanField(default=True)


    def __str__(self):
        return self.full_name
    
class Service(models.Model):
    name = models.CharField(max_length=255)
    description = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10,decimal_places=2)
    duration = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_available = models.BooleanField(default=True)
    category = models.ForeignKey(ServiceCategory,on_delete=models.SET_NULL,null=True)
    mechanic = models.ForeignKey(Mechanic,on_delete=models.SET_NULL,null=True)

    def __str__(self):
        return self.name


