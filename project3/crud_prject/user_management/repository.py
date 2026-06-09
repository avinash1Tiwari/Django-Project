from django.db import connection


class EmployeeRepository:

    @staticmethod
    def get_emp_salary(salary):
        query = """
                SELECT id, name, email, salary, department FROM user_management_employee
                WHERE salary >= %s
                """
        
        with connection.cursor() as cursor:
            cursor.execute(query,[salary])

            columns = [col[0] for col in cursor.description]
            rows = cursor.fetchall()
        return [
            dict(zip(columns,row)) for row in rows
        ]