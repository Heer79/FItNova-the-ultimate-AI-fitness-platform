from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .models import User

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard:index')
        
    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')
        user = authenticate(request, username=u, password=p)
        if user is not None:
            login(request, user)
            return redirect('dashboard:index')
        else:
            messages.error(request, 'Invalid username or password')
            
    return render(request, 'accounts/login.html')

def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard:index')
        
    if request.method == 'POST':
        u = request.POST.get('username')
        e = request.POST.get('email')
        p = request.POST.get('password')
        
        if not u or not e or not p:
            messages.error(request, 'Please fill in all fields.')
        elif User.objects.filter(username=u).exists():
            messages.error(request, 'Username already exists')
        elif User.objects.filter(email=e).exists():
            messages.error(request, 'Email already exists')
        else:
            user = User.objects.create_user(username=u, email=e, password=p)
            login(request, user)
            return redirect('dashboard:index')
            
    return render(request, 'accounts/register.html')

def logout_view(request):
    logout(request)
    return redirect('dashboard:index')
