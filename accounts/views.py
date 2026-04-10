from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.forms import PasswordChangeForm
from .forms import CustomUserCreationForm, UserUpdateForm
from jobs.models import Job, Application


def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}!')
            login(request, user)
            return redirect('accounts:dashboard')
    else:
        form = CustomUserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})


@login_required
def dashboard(request):
    user = request.user
    
    if user.user_type == 'admin':
        # Admin dashboard
        total_users = User.objects.filter(user_type='housewife').count()
        total_jobs = Job.objects.count()
        total_applications = Application.objects.count()
        pending_applications = Application.objects.filter(status='pending').count()
        
        context = {
            'total_users': total_users,
            'total_jobs': total_jobs,
            'total_applications': total_applications,
            'pending_applications': pending_applications,
            'recent_applications': Application.objects.all().order_by('-created_at')[:5]
        }
    else:
        # Housewife dashboard
        posted_jobs = Job.objects.filter(posted_by=user)
        applications = Application.objects.filter(applicant=user)
        
        context = {
            'posted_jobs': posted_jobs,
            'applications': applications,
            'available_jobs': Job.objects.filter(status='open').exclude(posted_by=user)[:5]
        }
    
    return render(request, 'accounts/dashboard.html', context)


@login_required
def profile(request):
    if request.method == 'POST':
        form = UserUpdateForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your profile has been updated successfully!')
            return redirect('accounts:profile')
    else:
        form = UserUpdateForm(instance=request.user)
    
    return render(request, 'accounts/profile.html', {'form': form})


@login_required
def change_password(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'Your password was successfully updated!')
            return redirect('accounts:profile')
    else:
        form = PasswordChangeForm(request.user)
    
    return render(request, 'accounts/change_password.html', {'form': form})