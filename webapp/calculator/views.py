from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def display(request):
    if request.method == "GET":
        return render(request,"calculator/home.html")
    if request.method == "POST":
        pass

def home(request):
    if request.method == "GET":
        return render(request,"calculator/home.html")
    if request.method == "POST":
        pass

def login(request):
    if request.method == "GET":
        return render(request,"calculator/login.html")
    if request.method == "POST":
        pass

def signup(request):
    if request.method == "GET":
        return render(request,"calculator/signup.html")
    if request.method == "POST":
        pass