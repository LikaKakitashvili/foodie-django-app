from django.http import HttpResponse
from django.shortcuts import redirect, render
from django.contrib.auth import login
from django.contrib import messages

from accounts.forms import UserProfileForm, UserRegistrationForm
from accounts.models import UserProfile   

def register(request):
    if request.method == "POST":
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            new_user = form.save()
            login(request, new_user)
            messages.success(request, "You registered successfully")
            return redirect("foodie_app:index")
    else:
        form = UserRegistrationForm()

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