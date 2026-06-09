from rest_framework.decorators import api_view
from ..repository import EmployeeRepository
from rest_framework.response import Response
from rest_framework import status


@api_view(['GET'])
def get_employee_salary(request):
    min_salary = request.query_params.get("min_salary")

    try:
        min_salary = int(min_salary)
        employees = EmployeeRepository.get_emp_salary(min_salary)
        return Response(
            {
                "message": "Employees fetched successfully",
                "count": len(employees),
                "data": employees,
                "status": True
            },
            status=status.HTTP_200_OK
        )
    except Exception as e:
        if isinstance(e,ValueError):
            return Response({
            "message" : "invalid integer",
            "error": str(e)
              }, status=status.HTTP_400_BAD_REQUEST)

        return Response({
            "message" : "somethin went wrong",
            "error": str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    # employees = EmployeeRepository.get_emp_salary(min_salary)
    # return Response(
    #     {
    #         "message": "Employees fetched successfully",
    #         "count": len(employees),
    #         "data": employees,
    #         "status": True
    #     },
    #     status=status.HTTP_200_OK
    # )
    