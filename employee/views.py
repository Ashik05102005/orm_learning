from django.shortcuts import render
from .models import Employee
from django.db.models import F , Count , Avg , Sum , Min , Max
from django.contrib.auth import authenticate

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

def employee_summery(request):
    res = Employee.objects.aggregate(
        total_employees = Count('id') , 
        total_salary = Sum('salary'),
        average_salary = Avg('salary'),
        highest_salary = Max('salary'),
        lowest_salary = Min('salary'),
    )
    print(res)
    return render(request , 'employee_summery.html',{'res' : res})

def value_view(request):
    # employee_names = 

    context = {
        'employee_names' :Employee.objects.values('name'),
        'employee_name_and_salaries' : Employee.objects.values('name' , 'salary'),
        'employee_name_values_list' : Employee.objects.values_list('name' , flat=True) ,
        'employee_name_with_named_tuple' : Employee.objects.values_list('name' , 'salary' , named=True) ,
        'unique_departments' : Employee.objects.values('department').distinct()
    }
    print(context)
    return render(request , 'values.html' , context)

from django.shortcuts import render
from django.db.models import F
from .models import Employee


def F_function(request):

    # LEVEL 1 - Basic field comparisons
    # ----------------------------------

    emp_salary_gt_bonus = Employee.objects.filter(
        salary__gt=F('bonus')
    )

    emp_salary_eq_bonus = Employee.objects.filter(
        salary=F('bonus')
    )

    emp_bonus_gt_10_percentage = Employee.objects.filter(
        bonus__gt=F('salary') * 0.10
    )

    emp_salary_lt_bonus_mul_2 = Employee.objects.filter(
        salary__lt=F('bonus') * 2
    )


    # LEVEL 2 - Mathematical operations
    # ----------------------------------

    salary_gt_bonus_plus_20000 = Employee.objects.filter(
        salary__gt=F('bonus') + 20000
    )

    salary_gt_bonus_mul_2 = Employee.objects.filter(
        salary__gt=F('bonus') * 2
    )

    bonus_gt_half_salary = Employee.objects.filter(
        bonus__gt=F('salary') * 0.5
    )

    salary_eq_bonus_mul_5 = Employee.objects.filter(
        salary=F('bonus') * 5
    )



    # LEVEL 3 - Annotate calculations
    # ----------------------------------

    salary_and_bonus = Employee.objects.annotate(
        total_income=F('salary') + F('bonus')
    )

    salary_after_deduct_bonus = Employee.objects.annotate(
        remaining_salary=F('salary') - F('bonus')
    )

    salary_incr_by_10_percentage = Employee.objects.annotate(
        increased_salary=F('salary') * 1.10
    )


    # CONTEXT
    # ----------------------------------

    context = {

        # LEVEL 1
        'emp_salary_gt_bonus': emp_salary_gt_bonus,
        'emp_salary_eq_bonus': emp_salary_eq_bonus,
        # 'emp_age_gt_experience': emp_age_gt_experience,
        'emp_bonus_gt_10_percentage': emp_bonus_gt_10_percentage,
        'emp_salary_lt_bonus_mul_2': emp_salary_lt_bonus_mul_2,
        # 'emp_age_gt_experience_plus_10': emp_age_gt_experience_plus_10,

        # LEVEL 2
        'salary_gt_bonus_plus_20000': salary_gt_bonus_plus_20000,
        'salary_gt_bonus_mul_2': salary_gt_bonus_mul_2,
        # 'age_lt_experience_mul_5': age_lt_experience_mul_5,
        'bonus_gt_half_salary': bonus_gt_half_salary,
        'salary_eq_bonus_mul_5': salary_eq_bonus_mul_5,
        # 'age_gt_experience_mul_3': age_gt_experience_mul_3,

        # LEVEL 3
        'salary_and_bonus': salary_and_bonus,
        'salary_after_deduct_bonus': salary_after_deduct_bonus,
        'salary_incr_by_10_percentage': salary_incr_by_10_percentage,

    }

    return render(request, 'F_function.html', context)


def manager_view(request):

    # LEVEL 1 - Basic methods
    all_employees = Employee.objects.all_employees()
    high_salary = Employee.objects.high_salary()
    low_salary = Employee.objects.low_salary()
    young_employees = Employee.objects.young_employees()
    it_employees = Employee.objects.it_employees()


    # LEVEL 2 - Methods with parameters
    salary_greater_than = Employee.objects.salary_greater_than(40000)

    salary_between = Employee.objects.salary_between(
        30000, 60000
    )

    employees_by_department = Employee.objects.employees_by_department('IT')

    employees_by_age = Employee.objects.employees_by_age(
        25, 35
    )

    employees_with_bonus = Employee.objects.employees_with_bonus(5000)


    # LEVEL 3 - Combining ORM methods
    salary_gt_bonus = Employee.objects.salary_gt_bonus()

    total_income_gt_60000 = Employee.objects.total_income_gt_60000()

    sort_by_salary_in_desc = Employee.objects.sort_by_salary_in_desc()

    non_it_employees = Employee.objects.non_it_employees()


    # CONTEXT
    context = {

        # LEVEL 1
        'all_employees': all_employees,
        'high_salary': high_salary,
        'low_salary': low_salary,
        'young_employees': young_employees,
        'it_employees': it_employees,

        # LEVEL 2
        'salary_greater_than': salary_greater_than,
        'salary_between': salary_between,
        'employees_by_department': employees_by_department,
        'employees_by_age': employees_by_age,
        'employees_with_bonus': employees_with_bonus,

        # LEVEL 3
        'salary_gt_bonus': salary_gt_bonus,
        'total_income_gt_60000': total_income_gt_60000,
        'sort_by_salary_in_desc': sort_by_salary_in_desc,
        'non_it_employees': non_it_employees,
    }

    return render(request, 'manager.html', context)





