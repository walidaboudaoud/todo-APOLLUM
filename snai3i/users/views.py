from django.shortcuts import render
from django.http import HttpResponse
def home(request):
    return HttpResponse( "Hello, snai3i")
# Create your views here.
