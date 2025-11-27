from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .serializers import passenger_s
import json
from traincontrol.models import traindetails
from django.contrib.auth.decorators import login_required

# @login_required
def alldetails(req):
    data=list(traindetails.objects.values())
    print(data)
    if data:
        return JsonResponse({'data':data})
    else:
        return HttpResponse("no data")

@csrf_exempt
def p_details(req):
    if req.method=="POST":
        data=json.loads(req.body)
        serialized_data=passenger_s(data=data)
        if serialized_data.is_valid():
            serialized_data.save()
            return JsonResponse({"data":serialized_data.data})
        else:
            return HttpResponse("error")
