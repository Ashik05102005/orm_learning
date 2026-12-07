from django.db import models
from django.db.models import F 

class EmployeeManager(models.Manager):
    # level - 1 
    # ---------
    def all_employees(self):
        return self.all()
    
    def high_salary(self):
        return self.filter(salary__gt = 50000)
    
    def low_salary(self):
        return self.filter(salary__lt = 35000)

    def young_employees(self):
        return self.filter(age__lt = 25)

    def it_employees(self):
        return self.filter(department = 'IT')

    # level - 2 
    # -----------
    def salary_greater_than(self,amount):
        return self.filter(salary__gt = amount)

    def salary_between(self,min_amount , max_amount):
        return self.filter(salary__gt = min_amount , salary__lt = max_amount)

    def employees_by_department(self , department):
        return self.filter(department = department)

    def employees_by_age(self ,min_age, max_age) :
        return self.filter(age__lte = max_age , age__gte= min_age)
    
    def employees_with_bonus(self,min_bonus):
        return self.filter(bonus__gt = min_bonus)

    # level - 3 
    # -------------
    def salary_gt_bonus(self):
        return self.filter(salary__gt = F('bonus'))

    def total_income_gt_60000(self):
        return self.annotate(total_income = F('salary') + F('bonus')).filter(total_income__gt = 60000)

    def sort_by_salary_in_desc(self):
        return self.order_by('-salary')

    def non_it_employees(self):
        return self.exclude(department = "IT")

# Create your models here.
class Employee(models.Model):
    name = models.CharField(max_length=50)
    age = models.IntegerField()
    salary = models.DecimalField(max_digits=10 , decimal_places=2)
    bonus = models.DecimalField(max_digits=8 , decimal_places=2 , default=1000)
    department = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    joining_date = models.DateField()
    is_active = models.BooleanField(default=True)

    objects = EmployeeManager()

    def __str__(self):
        return self.name


employees = list(Employee.objects.all())
for emp in employees:
    if emp.department == "IT":
        emp.salary += 5000
    elif emp.department == 'HR':
        emp.salary -= 5000
    else :
        emp.salary += 999

Employee.objects.bulk_update(
    employees ,
    ['salary']
)
