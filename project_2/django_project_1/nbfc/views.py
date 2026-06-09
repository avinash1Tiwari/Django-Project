from django.shortcuts import render

from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from django.http import JsonResponse
from .models.loanUser import LoansUser
from .serializers import LoanUserSerializer
# Create your views here.
from rest_framework.views import APIView



@api_view(['GET','POST'])
def healtTest(request):

    if request.method == "GET":
        return Response({
            "message" : "app working fine",
            "status":True
        }, status=status.HTTP_200_OK)




@api_view(['GET','POST'])
def getLoanUser(request):
    if request.method == "GET":
        loanUsers = LoansUser.objects.all()
        serializer = LoanUserSerializer(loanUsers,many = True)
        return Response(serializer.data,status=status.HTTP_200_OK)

    if request.method == "POST":
        serializer = LoanUserSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)    
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

# def healtTest(request):
#     return JsonResponse( {"message" : "app working fine",
#         "status":True
#     })



class LoanUsers(APIView):
    def get(self,reauest):
        loanUsers = LoansUser.objects.all()
        serializer = LoanUserSerializer(loanUsers,many = True)

        if serializer.is_valid():
            return Response(serializer.data,status=status.HTTP_200_OK)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    def post(self,request):
        serializer = LoanUserSerializer(request.data,LoanUserSerializer)
        if serializer.is_valid():
            serializer.save()
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    


class LoanUserDetails(APIView):
    def get(self,request,pk):
        try:
           loanUser = LoansUser.objects.get(pk=pk)
        except LoansUser.DoesNotExist:
            return Response("user not found",400)
