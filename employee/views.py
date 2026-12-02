from django.shortcuts import render
from .models import Employee

# Create your views here.
def level_1(request):
    all_employees = Employee.objects.all()
    it_employees = Employee.objects.filter(department__iexact = 'IT' )
    employee_from_kochi = Employee.objects.filter(city__exact = "Kochi")
    employee_named_ashik = Employee.objects.filter(name__iexact = "ashik")
    employees_with_salary_50000 = Employee.objects.filter(salary = 50000 )
    active_employees = Employee.objects.filter(is_active = True)
    inactive_employees = Employee.objects.filter(is_active = False)
    context = {
    'employee_sections': {
        'All Employees': all_employees,
        'IT Employees': it_employees,
        'Employees from Kochi': employee_from_kochi,
        'Employee Named Ashik': employee_named_ashik,
        'Employees with Salary 50000': employees_with_salary_50000,
        'Active Employees': active_employees,
        'Inactive Employees': inactive_employees,
        }
    }
    return render(request, 'level_1.html' , context)

def level_2(request):
    name_contains_a = Employee.objects.filter(name__icontains = 'a')
    name_startswith_a = Employee.objects.filter(name__istartswith = 'A')
    name_endswith_n = Employee.objects.filter(name__iendswith = 'n')
    it_employees = Employee.objects.filter(department = 'IT')
    city_startswith_k = Employee.objects.filter(city__istartswith = 'K')
    name_not_contain_a = Employee.objects.exclude(name__icontains = 'a')