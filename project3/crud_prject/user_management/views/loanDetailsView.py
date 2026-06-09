from ..models import LoanDetails
from rest_framework.response import Response
from rest_framework import status
from ..serializers import LoanDetailsSerializer
from rest_framework.views import APIView


class LoanDetailsView(APIView):
    def get(self,request):
        try:
          loanDetails = LoanDetails.objects.all()
        except LoanDetails.DoesNotExist:
          return Response("No any loanDetails doesnot exist", status=status.HTTP_404_OK)

        serializer = LoanDetailsSerializer(loanDetails,many=True)
        return Response(serializer.data,status = status.HTTP_200_OK)
        
    def post(self,request):
       print("===================request came=============================")
       serializer = LoanDetailsSerializer(data = request.data)
       if serializer.is_valid():
          serializer.save()
          return Response(serializer.data,status= status.HTTP_201_CREATED)
       else:
          return Response(serializer.errors,status=status.HTTP_500_INTERNAL_SERVER_ERROR)



class LoanDetailViewIndivisual(APIView):
   
   def get_object(self,pk):
    try:
       return LoanDetails.objects.get(pk=pk)
    except LoanDetails.DoesNotExist:
        return None
    
   def get(self,request,pk):
      loanDetails = self.get_object(pk=pk)
      if loanDetails is not None:
        serializer = LoanDetailsSerializer(loanDetails)
        return Response(serializer.data,status=status.HTTP_200_OK)
      
      return Response(
         {
         "message":"loanDetails with given id  doesnot exist",
         "status" : False
      }, status=status.HTTP_400_BAD_REQUEST)
  
   
   def put(self,request,pk):
      loanDetails = self.get_object(pk=pk)
      if loanDetails is None:
          return Response(
            {
            "message":"loanDetails with given id  doesnot exist",
            "status" : False
            }, status=status.HTTP_400_BAD_REQUEST)

      serializer = LoanDetailsSerializer(loanDetails,data = request.data)
      if serializer.is_valid():
        serializer.save()
        return Response({
            "message" : "loan Updated successfully",
            "loanDetails" : serializer.data
        }, status=status.HTTP_200_OK)
      else:
        return Response(serializer.errors,status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    

   def delete(self,request,pk):
      loanDetails = self.get_object(pk=pk)
      if loanDetails is None:
          return Response(
            {
            "message":"loanDetails with given id  doesnot exist",
            "status" : False
            }, status=status.HTTP_400_BAD_REQUEST)

      
      loanDetails.delete()
      return Response(
         {
            "message" : "LoanDetails deleted successfully",
         },
         status=status.HTTP_204_NO_CONTENT
      )
   
   def patch(self,request,pk):
      loanDetails = self.get_object(pk)
      if loanDetails is None:
          return Response(
            {
            "message":"loanDetails with given id  doesnot exist",
            "status" : False
            }, status=status.HTTP_400_BAD_REQUEST)
      serializer = LoanDetailsSerializer(loanDetails,data = request.data,partial=True)
      if serializer.is_valid():
         serializer.save()
         return Response({
            "message" : "loan Updated successfully",
            "loanDetails" : serializer.data
        }, status=status.HTTP_200_OK)
      else:
        return Response(serializer.errors,status=status.HTTP_500_INTERNAL_SERVER_ERROR)