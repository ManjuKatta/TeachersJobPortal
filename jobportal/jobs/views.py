import logging
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.models import Group
from django.contrib.auth.forms import AuthenticationForm
from .models import JobPosting, Application, Profile
from .forms import JobPostingForm, ApplicationForm, ExtendedUserCreationForm, ProfileForm

def home(request):
    jobs = JobPosting.objects.all().order_by('-created_at')
    return render(request, 'home.html', {'jobs': jobs})

logger = logging.getLogger(__name__)

def register(request):
    if request.method == 'POST':
        form = ExtendedUserCreationForm(request.POST)
        if form.is_valid():
            logger.info("Form is valid. Saving user...")
            user = form.save()
            logger.info(f"User {user.username} created successfully.")
            user = authenticate(username=form.cleaned_data['username'], password=form.cleaned_data['password1'])
            if user is None:
                logger.error(f"Authentication failed for user: {user.username}")
                return render(request, 'register.html', {'form': form, 'error': 'Authentication failed. Please try again.'})
            login(request, user)
            logger.info(f"User {user.username} logged in successfully. Redirecting to dashboard...")
            return redirect('dashboard')
        else:
            logger.error(f"Form errors: {form.errors}")
            return render(request, 'register.html', {'form': form, 'error': 'Please correct the errors below.'})
    else:
        form = ExtendedUserCreationForm()
    return render(request, 'register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('home')

@login_required
def dashboard(request):
    if request.user.groups.filter(name='Teacher').exists():
        return redirect('teacher_dashboard')
    elif request.user.groups.filter(name='Institution').exists():
        return redirect('institution_dashboard')
    return redirect('home')

@login_required
def teacher_dashboard(request):
    if not request.user.groups.filter(name='Teacher').exists():
        return redirect('home')
    jobs = JobPosting.objects.all()
    applications = Application.objects.filter(applicant=request.user)
    profile = Profile.objects.get(user=request.user)
    return render(request, 'teacher_dashboard.html', {'jobs': jobs, 'applications': applications, 'profile': profile})

@login_required
def institution_dashboard(request):
    if not request.user.groups.filter(name='Institution').exists():
        return redirect('home')
    jobs = JobPosting.objects.filter(posted_by=request.user)
    profile = Profile.objects.get(user=request.user)
    return render(request, 'institution_dashboard.html', {'jobs': jobs, 'profile': profile})

@login_required
def profile_edit(request):
    profile = get_object_or_404(Profile, user=request.user)
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'profile_edit.html', {'form': form})

@login_required
def post_job(request):
    if not request.user.groups.filter(name='Institution').exists():
        return redirect('home')
    if request.method == 'POST':
        form = JobPostingForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.posted_by = request.user
            job.save()
            return redirect('institution_dashboard')
    else:
        form = JobPostingForm()
    return render(request, 'post_job.html', {'form': form})

@login_required
def apply_job(request, job_id):
    if not request.user.groups.filter(name='Teacher').exists():
        return redirect('home')
    job = get_object_or_404(JobPosting, id=job_id)
    if request.method == 'POST':
        form = ApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.applicant = request.user
            application.save()
            return redirect('teacher_dashboard')
    else:
        form = ApplicationForm()
    return render(request, 'apply_job.html', {'form': form, 'job': job})

@login_required
def applicants_list(request, job_id):
    if not request.user.groups.filter(name='Institution').exists():
        return redirect('home')
    job = get_object_or_404(JobPosting, id=job_id, posted_by=request.user)
    applications = Application.objects.filter(job=job)
    return render(request, 'applicants_list.html', {'job': job, 'applications': applications})

def job_detail(request, job_id):
    job = get_object_or_404(JobPosting, id=job_id)
    return render(request, 'job_detail.html', {'job': job})

# Simple chat bot view (backend placeholder for JS frontend integration)
@login_required
def chat_bot(request):
    # For now, just render the template; logic in JS
    return render(request, 'chat_bot.html')