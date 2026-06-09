from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .forms import StudentForm

@api_view(['GET','POST'])
def testApp(request):
    return Response("app is working", status=status.HTTP_200_OK)


from django.shortcuts import render
from .forms import StudentForm





def renderForm(request):

    if request.method == 'POST':

        studentForm = StudentForm(
            request.POST,
            request.FILES
        )

        if studentForm.is_valid():

            studentForm.save()

            return render(request, 'success.html')

    else:

        studentForm = StudentForm()

    return render(request, 'student.html', {'form': studentForm})