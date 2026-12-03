from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return render(request, 'main/index.html')
def index2(request):
    return HttpResponse("ČAU AHOJ")
def index3(request):
    return HttpResponse("ČAU KOČko")