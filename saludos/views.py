from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def hola(request):
    return HttpResponse("<h1>Hola mundo, soy Jeverlin</h1>")