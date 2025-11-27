from django.shortcuts import render,redirect
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
import json
from .serializers import userserializer

from django.shortcuts import render, redirect
from django.contrib import messages

def register_page(request):
    return render(request, 'dashboard/index.html')

def login_page(request):
    return render(request, 'dashboard/login.html')

@csrf_exempt
def register(req):
    if req.method == "POST":
        # data = json.loads(req.body)
        data=req.POST.dict()
        username = data["username"]
        email = data["email"]
        password = data["password"]
        serializer = userserializer(data=data)
        if serializer.is_valid():
            user = User.objects.create_user(username=username, email=email, password=password)
            return redirect('login_page')
            # return JsonResponse({"userdata": data})
        else:
            return HttpResponse("error")
    return JsonResponse({"error": "invalid method"})

@csrf_exempt
def login(req):
    if req.method=="POST":
        # data=json.loads(req.body)
        data=req.POST.dict()
        username=data["username"]
        password=data["password"]
        user=authenticate(username=username,password=password)
        if user:
                return HttpResponse("success")
        else:
                return HttpResponse("invalid credentials")
       