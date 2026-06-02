from django.http import HttpResponse
from django.shortcuts import render
from django.contrib.auth import authenticate, login as auth_login

# Create your views here.
def inicio(request):
    return render(request,'index.html')

def book(request):
    return render(request,'book.html')

def login_view(request):
    mensaje=''
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request,username=username,
                            password=password) 
        
    if user is not None:
            auth_login(request,user)
    else:
         mensaje = 'Usuario o contrasena inconrrectos'
    return render(request,'login.html')
