from django.db import models

# Create your models here.
class Employee(models.Model):
    name = models.CharField(max_length=50)
    age = models.IntegerField()
    salary = models.DecimalField(max_digits=10 , decimal_places=2)
    department = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    joining_date = models.DateField()
    is_active = models.BooleanField(default=True)