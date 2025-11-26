from django.shortcuts import render, redirect
from django.contrib.auth import login , logout , authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.views import PasswordResetView, PasswordResetConfirmView
from django.urls import reverse_lazy
from .forms import UserRegistrationForm, UserLoginForm, UserProfileForm

def register_view(request):
    #validate if the user is already authenticated
    if request.user.is_authenticated:
        return redirect('media_assets:dashboard')
    

    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        # if user has filled in all required inputs
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Welcome {user.username}! Your account has been successfully created!')
            return redirect('media_assets:dashboard')
    else:
        form = UserRegistrationForm()  # default http method here is get
    return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    #validate if the user is already authenticated
    if request.user.is_authenticated:
        return redirect('media_assets:dashboard')
    
    if request.method == 'POST':
        form = UserLoginForm(request, data=request.POST)
        # if user has filled in all required inputs
        if form.is_valid():
            # pick up entries for username and password
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            # Django authenticate to validate credentials
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back {username}')
                return redirect('media_assets:dashboard')
            else:
                messages.error(request, 'Invalid username or password')
    else:
        form = UserLoginForm(request)
    return render(request, 'accounts/login.html', {'form': form})
        

# Create your views here.
##logout - check ifuser is logged in - @ligin_required
@login_required
def logout_view(request):
    #inbuilt call
    logout(request)
    messages.info(request, f"You have logged out!!")
    return redirect('accounts:login')

@login_required
def profile_view(request):
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, f"Profile saved successfully")
            return redirect('accounts:profile')
    else:
        form = UserProfileForm(instance=request.user)

    return render(request, 'accounts/profile.html', {'form': form})

class CustomPasswordResetView(PasswordResetView):
    #interface chenge
    template_name = 'accounts/password_reset.html'
    email_template_name = 'accounts/password_reset_email.html'
    success_url = reverse_lazy('accounts:password_reset_done')

class CustomPasswordResetConfirmView(PasswordResetConfirmView):
    template_name = 'accounts/password_reset_confirm.html'
    success_url = reverse_lazy('accounts:password_reset_complete')  # will launch when password is updated
