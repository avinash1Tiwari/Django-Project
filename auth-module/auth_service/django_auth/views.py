from django.shortcuts import render

# Create your views here.
from django.db.models import Count, Sum, Avg, Max, Min
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from .models import Employee
from .serializers import AuthUserSerailizers,UserLoginSerializer

from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from .models import AuthUser
from .serializers import UserProfileSerializer
from rest_framework.permissions import IsAuthenticated,AllowAny

def get_tokens_for_user(user):

    refresh = RefreshToken.for_user(user)

    return {
        'refresh': str(refresh),
        'access': str(refresh.access_token),
    }



@api_view(['GET'])
def employee_aggregation(request):
    data = Employee.objects.aggregate(
        total_employees=Count('id'),
        total_salary=Sum('salary'),
        average_salary=Avg('salary'),
        maximum_salary=Max('salary'),
        minimum_salary=Min('salary'),
        average_age=Avg('age')
    )

    return Response(data)




# user registration
class UserRegistrationView(APIView):
    permission_classes = [AllowAny]
    def post(self,request,format=None):
        serializer = AuthUserSerailizers(data = request.data)
        if serializer.is_valid(raise_exception=True):
            user = serializer.save()
            token = get_tokens_for_user(user)
            return Response({
                'token': token,
                'msg': 'Registration Successful'
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


class UserLoginView(APIView):
    permission_classes = [AllowAny]
    def post(self, request, format=None):
        serializer = UserLoginSerializer(data=request.data)

        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data.get('email')
        password = serializer.validated_data.get('password')

        user = authenticate(email=email, password=password)

        if user is not None:
            token = get_tokens_for_user(user)

            return Response({
                'token': token,
                'msg': 'Login Successful'
            }, status=status.HTTP_200_OK)

        return Response({
            'errors': {
                'non_field_errors': ['Email or Password is not valid']
            }
        }, status=status.HTTP_401_UNAUTHORIZED)



class UserProfileView(APIView):
    def get(self,request,pk):
        userProfile = AuthUser.objects.get(pk=pk)
        serializer = UserProfileSerializer(userProfile)
        # if serializer.is_valid():
        return Response(serializer.data,status=200)
        # return Response(serializer.errors,status = 400)