from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from ..models import CrudAdditionalDetails,CrudUser
from ..serializers import CrudUserSerializer,CrudUserAdditionalInfoSerializer

@api_view(['GET','POST'])
def userDetails(request):
    if request.method == "GET":
        try:
          userDetails = CrudAdditionalDetails.objects.select_related("user").all()
        except CrudAdditionalDetails.DoesNotExist:
           return Response("user not found",status=status.HTTP_400_OK)
        
        serializer = CrudUserAdditionalInfoSerializer(userDetails,many=True)

        return Response(serializer.data,status=status.HTTP_200_OK)
    
    if request.method == "POST":
       serializer = CrudUserSerializer(data = request.data)
       if serializer.is_valid():
          serializer.save()
          return Response(serializer.data,status=status.HTTP_201_CREATED)
       else:
          return Response(serializer.errors,status=status.HTTP_500_INTERNAL_SERVER_ERROR)

