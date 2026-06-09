from django.shortcuts import render

# Create your views here.

from django.http import JsonResponse

def home(request):
    return JsonResponse("Jai shree Ram!!",safe=False)