from django.shortcuts import render, HttpResponse, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,logout,login
from .models import Note
from django.contrib.auth.decorators import login_required


# Create your views here.


def index(request):
    if request.user.is_anonymous:      
        return redirect('/login')
    
    return render(request, 'index.html')


def loginUser(request):
    if request.method == 'POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        # check user has correct creadentils or not
        user = authenticate(username=username, password=password)

        if user is not None:
            # A backend authenticated the credentials
            login(request,user)
            return redirect("/")
            ...
        else:
            # No backend authenticated the credentials
             return render(request, 'login.html')
         
    return render(request, 'login.html')



@login_required
def home_view(request):
    if request.method == "POST":
        content = request.POST.get("content")
        if content:
            Note.objects.create(user=request.user, content=content)

    notes = Note.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "index.html", {"notes": notes})
   

def logoutUser(request):
    logout(request)
    return redirect('/login')