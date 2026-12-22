from django.shortcuts import render
from django.http import HttpResponse, JsonResponse

def index(request):
    return HttpResponse('<H1>Home Page</H1>')

def about(request):
    return HttpResponse('<H1>About Page</H1>')

def contact(request):
    return HttpResponse('<H1>Contact Page</H1>')

