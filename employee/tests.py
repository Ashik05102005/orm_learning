from django.test import TestCase

# Create your tests here.

from django.db import connection

with connection.cursor() as cursor :
    cursor.execute("SELECT * FROM employee_employee")
    columns = [column[0] for column in cursor.description ]
    rows = [ dict(zip(columns,row)) for row in cursor.fetchall()]
    print(rows)

with connection.cursor() as cursor:
    cursor.execute('SELECT COUNT(salary) FROM employee_employee')
    res = cursor.fetchone()
    print(res)