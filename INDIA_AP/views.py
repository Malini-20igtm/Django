from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def chittoor(request):
    user_name="tony"
    age=45
    context={
        "name":user_name,
        "age":age
        }
    response="<h1>Welcome to chittoor</h1>"
    return render(request,"index1.html",context)
def kadapa(request):
    response="<h1>This is kadapa</h1>"
    return HttpResponse(response)