from django.db import models
from django.contrib.auth.models import User, Group

class JobPosting(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=200)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    posted_by = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'groups__name': 'Institution'})
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(blank=True)
    location = models.CharField(max_length=200, blank=True)
    resume = models.FileField(upload_to='resumes/', blank=True, null=True)
    logo = models.ImageField(upload_to='logos/', blank=True, null=True)
    role = models.CharField(max_length=20, choices=[('teacher', 'Teacher'), ('institution', 'Institution')])

    def __str__(self):
        return f"{self.user.username}'s Profile"

class Application(models.Model):
    job = models.ForeignKey(JobPosting, on_delete=models.CASCADE)
    applicant = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'groups__name': 'Teacher'})
    cover_letter = models.TextField(blank=True)
    resume = models.FileField(upload_to='applications/', blank=True, null=True)
    applied_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.applicant.username} - {self.job.title}"