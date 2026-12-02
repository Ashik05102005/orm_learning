from django.shortcuts import render
from .models import Employee
from django.db.models import F , Count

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
    it_employees = Employee.objects.filter(department__iexact = 'IT')
    city_startswith_k = Employee.objects.filter(city__istartswith = 'K')
    name_not_contain_a = Employee.objects.exclude(name__icontains = 'a')

    context = {
        'employee_sections': {
            'Names containing A': name_contains_a,
            'Names starting with A': name_startswith_a,
            'Names ending with N': name_endswith_n,
            'IT Department Employees': it_employees,
            'Cities starting with K': city_startswith_k,
            'Names not containing A': name_not_contain_a,
        }
    }
    return render(request , 'level_2.html' , context)

def level_3(request) :
    salary_greater_than_40000 = Employee.objects.filter(salary__gt = 40000)
    salary_greater_than_or_equal_50000 = Employee.objects.filter(salary__gte = 50000)
    employees_age_less_than_25 = Employee.objects.filter(age__lt = 25)
    employees_age_less_than_or_equal_28 = Employee.objects.filter(age__lte = 28)
    employees_with_salary_between_30000_and_60000 = Employee.objects.filter(salary__range = (30000 , 60000))
    employee_age_less_than_25_and_salary_lt_60000 = Employee.objects.filter(age__lt = 25 , salary__lt = 60000 )

    context = {
        'employee_sections': {
            'Salary Greater Than 40000': salary_greater_than_40000,
            'Salary Greater Than or Equal to 50000': salary_greater_than_or_equal_50000,
            'Age Less Than 25': employees_age_less_than_25,
            'Age Less Than or Equal to 28': employees_age_less_than_or_equal_28,
            'Salary Between 30000 and 60000': employees_with_salary_between_30000_and_60000,
            'Age Less Than 25 and Salary Less Than 60000': employee_age_less_than_25_and_salary_lt_60000,
        }
    }

    return render(request , 'level_3.html' , context)

def anual_salary(request):
    employees_anual_salary = Employee.objects.annotate(
        anual_salary = F('salary') * 12
    )
    return render(request , 'anual_salary_list.html', {'employees_anual_salary' : employees_anual_salary})

def department_count(request):
    department_count = Employee.objects.values('department').annotate(
        employee_count = Count('id')
    )
    return render(request , 'department_list.html' , {'department_count' : department_count})