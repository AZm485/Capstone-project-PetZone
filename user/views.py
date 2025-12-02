from django.shortcuts import render, redirect 
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm 
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .forms import ProfileForm
# Create your views here.
def register_view(request):
    if request.method == "POST": 
        form = UserCreationForm(request.POST) 
        if form.is_valid(): 
            login(request,form.save())
            return redirect("products:product_list")
    else:
        form = UserCreationForm()
    return render(request, "user/register.html", { "form": form })

def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid(): 
            login(request, form.get_user())
            return redirect("products:product_list")

    else:
        form = AuthenticationForm()
    return render(request, "user/login.html", { "form": form })

def logout_view(request):
    if request.method == "POST":
        logout(request)
        return redirect("products:product_list")
    
@login_required
def profile_view(request):
    profile = request.user.profile
    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('products:product_list')  
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'user/profile.html', {'form': form})
