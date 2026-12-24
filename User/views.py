from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from User.forms import UserRegisterForm, UserUpdateForm, ProfileUpdateForm
from django.contrib.auth import authenticate,login,logout
from .models import Profile

from User.forms import UserRegisterForm


def logout_view(request):
    logout(request)
    return render(request,'User/logout.html')

def register_view(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            username = request.POST.get('username')
            messages.success(request, f'Account created for {username}!')
            return redirect('login-page')
        else:
            username = request.POST.get('username')
            messages.warning(request, f'Account  not created for {username}! Try again!')
            return redirect('register-page')
    else:
        form = UserRegisterForm()
        context = {'form':form}
        return render(request,'User/register.html',context)

@login_required(login_url='/user/login/')
def profile_view(request):
    profile,created = Profile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user.profile)
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, f'Your account has been updated!')
            return redirect('profile-page')
        else:
            messages.warning(request, f'Your account have been not updated!')
    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=request.user.profile)

    context = {
        'u_form':u_form,
        'p_form':p_form,
    }


    return render(request,'User/profile.html',context)

