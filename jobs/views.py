from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.db.models import Q
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.http import HttpResponseForbidden
from .models import Job, Application
from .forms import JobForm, ApplicationForm, JobSearchForm


class JobListView(ListView):
    model = Job
    template_name = 'jobs/job_list.html'
    context_object_name = 'jobs'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = Job.objects.filter(status='open').order_by('-created_at')
        form = JobSearchForm(self.request.GET)
        
        if form.is_valid():
            search = form.cleaned_data.get('search')
            category = form.cleaned_data.get('category')
            location = form.cleaned_data.get('location')
            min_budget = form.cleaned_data.get('min_budget')
            max_budget = form.cleaned_data.get('max_budget')
            
            if search:
                queryset = queryset.filter(
                    Q(title__icontains=search) | 
                    Q(description__icontains=search) |
                    Q(requirements__icontains=search)
                )
            
            if category:
                queryset = queryset.filter(category__icontains=category)
            
            if location:
                queryset = queryset.filter(location__icontains=location)
            
            if min_budget:
                queryset = queryset.filter(budget__gte=min_budget)
            
            if max_budget:
                queryset = queryset.filter(budget__lte=max_budget)
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_form'] = JobSearchForm(self.request.GET)
        return context


class JobDetailView(DetailView):
    model = Job
    template_name = 'jobs/job_detail.html'
    context_object_name = 'job'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.is_authenticated:
            context['user_application'] = Application.objects.filter(
                job=self.object, applicant=self.request.user
            ).first()
        context['applications'] = self.object.applications.all().order_by('-created_at')
        return context


class JobCreateView(LoginRequiredMixin, CreateView):
    model = Job
    form_class = JobForm
    template_name = 'jobs/job_form.html'
    success_url = reverse_lazy('jobs:job_list')
    
    def form_valid(self, form):
        form.instance.posted_by = self.request.user
        messages.success(self.request, 'Job posted successfully!')
        return super().form_valid(form)


class JobUpdateView(LoginRequiredMixin, UpdateView):
    model = Job
    form_class = JobForm
    template_name = 'jobs/job_form.html'
    success_url = reverse_lazy('jobs:job_list')
    
    def dispatch(self, request, *args, **kwargs):
        job = self.get_object()
        if job.posted_by != request.user and request.user.user_type != 'admin':
            return HttpResponseForbidden("You don't have permission to edit this job.")
        return super().dispatch(request, *args, **kwargs)
    
    def form_valid(self, form):
        messages.success(self.request, 'Job updated successfully!')
        return super().form_valid(form)


class JobDeleteView(LoginRequiredMixin, DeleteView):
    model = Job
    template_name = 'jobs/job_confirm_delete.html'
    success_url = reverse_lazy('jobs:job_list')
    
    def dispatch(self, request, *args, **kwargs):
        job = self.get_object()
        if job.posted_by != request.user and request.user.user_type != 'admin':
            return HttpResponseForbidden("You don't have permission to delete this job.")
        return super().dispatch(request, *args, **kwargs)
    
    def delete(self, request, *args, **kwargs):
        messages.success(request, 'Job deleted successfully!')
        return super().delete(request, *args, **kwargs)


@login_required
def apply_for_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    
    if job.posted_by == request.user:
        messages.error(request, 'You cannot apply for your own job.')
        return redirect('jobs:job_detail', pk=job_id)
    
    if Application.objects.filter(job=job, applicant=request.user).exists():
        messages.error(request, 'You have already applied for this job.')
        return redirect('jobs:job_detail', pk=job_id)
    
    if request.method == 'POST':
        form = ApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.applicant = request.user
            application.save()
            messages.success(request, 'Your application has been submitted successfully!')
            return redirect('jobs:job_detail', pk=job_id)
    else:
        form = ApplicationForm()
    
    return render(request, 'jobs/apply_job.html', {'form': form, 'job': job})


@login_required
def update_application_status(request, application_id):
    if request.user.user_type != 'admin':
        return HttpResponseForbidden("You don't have permission to update application status.")
    
    application = get_object_or_404(Application, id=application_id)
    
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in ['pending', 'accepted', 'rejected']:
            application.status = new_status
            application.save()
            messages.success(request, f'Application status updated to {new_status}.')
    
    return redirect('jobs:job_detail', pk=application.job.id)