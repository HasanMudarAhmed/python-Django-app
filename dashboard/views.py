from django.shortcuts import render

def home(request):
    return render(request, "dashboard/home.html")

def about(request):
    return render(request, "dashboard/about.html")

def hasan(request):
    return render(request, "dashboard/hasan.html")




def basics(request):
    context = {
        "name": "Hasan",
        "age": 34,
        "numbers": [1, 2, 3, 4, 5],
        "user": {"name": "Ali", "city": "Baghdad"},
        "greeting": "Hello Hasan!",
    }
    return render(request, "dashboard/basics.html", context)
