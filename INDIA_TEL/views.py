from django.shortcuts import render
from django.http import HttpResponse
from . import templates

# Create your views here.
def hyd(request):
    places=["golkonda","sanghi","charminar","chilkur","ramoji film city"
    ]
    context={"places":places}
    return render(request,"index.html",context)
    
def warangal(request):
    response="<h1>This is warangal</h1>"
    return HttpResponse(response)
