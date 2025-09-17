from django.shortcuts import render

def dashboard(request):
    return render(request, "web/index.html")
def about(request):
    return render(request, "web/about.html")
def category(request):
    return render(request, "web/category.html")
def contact(request):
    return render(request, "web/contact.html")