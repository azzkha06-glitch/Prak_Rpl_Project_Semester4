from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout

def login_view(request):
    error = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect('daftar_mahasiswa')
        else:
            error = 'Username atau password salah!'
    return render(request, 'accounts/login.html', {'error': error})

def logout_view(request):
    auth_logout(request)
    return redirect('login')