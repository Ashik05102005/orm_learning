"""
URL configuration for orm project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from employee import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.level_1 , name = 'level_1'),
    path('level_2/' , views.level_2 , name= 'level_2'),
    path('level_3/' , views.level_3 , name='level_3') , 
    path('anual_salary/' , views.anual_salary , name = 'anual_salary') ,
    path('department_list/' , views.department_count , name='department_count' ) ,
    path('employee_summery/' , views.employee_summery , name = 'employee_summery'),
    path('values/' , views.value_view , name = 'values') ,
    path('f-function/' , views.F_function , name='F_function') ,
    path('manager-view/',views.manager_view , name='manager_view')
]
