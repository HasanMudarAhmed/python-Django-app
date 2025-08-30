from django.shortcuts import render

def login_view(request):
    return render(request, "useraccounts/login.html")

def register(request):
    return render(request, "useraccounts/register.html")
