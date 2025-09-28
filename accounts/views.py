from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login

from accounts.forms import UserProfileForm
from accounts.models import UserProfile   

from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect
from django.contrib import messages

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            new_user = form.save()
            login(request, new_user)
            messages.success(request, "You registered successfully")
            return redirect("foodie_app:index")
    else:
        form = UserCreationForm()

    return render(request, "registration/register.html", {"form": form})

def edit_user_profile(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        form = UserProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect("foodie_app:index")
    else:    
     form = UserProfileForm(instance=profile)
 
    return render(request, "registration/edit_profile.html", {"form": form})