from django.http import JsonResponse

def getResponse(request):
   return JsonResponse({
    "status": "success",
    "data": "Jai shree Ram!!"
})


def getDynamicResponse(request,id):
   return JsonResponse({
      "type" : "Dynamic Response",
      "value": f"reauest value is {id}"
   })


def article_by_year(request,year):
   return JsonResponse({
      "value": f"year-value from request is : {year}"
   })