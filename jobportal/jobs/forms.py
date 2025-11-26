from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User, Group
from .models import Profile, JobPosting, Application
import logging

logger = logging.getLogger(__name__)

class ExtendedUserCreationForm(UserCreationForm):
    role = forms.ChoiceField(choices=[('teacher', 'Teacher'), ('institution', 'Institution')])

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2', 'role')
        widgets = {
            'username': forms.TextInput(attrs={'placeholder': 'Enter username', 'required': True}),
            'email': forms.EmailInput(attrs={'placeholder': 'Enter email', 'required': True}),
            'password1': forms.PasswordInput(attrs={'placeholder': 'Enter password', 'required': True}),
            'password2': forms.PasswordInput(attrs={'placeholder': 'Confirm password', 'required': True}),
        }

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if User.objects.filter(username=username).exists():
            logger.warning(f"Username {username} already taken.")
            raise forms.ValidationError("This username is already taken. Please choose another.")
        return username

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            logger.warning(f"Email {email} already in use.")
            raise forms.ValidationError("This email is already in use.")
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            try:
                user.save()
                role = self.cleaned_data['role']
                group, _ = Group.objects.get_or_create(name=role.capitalize())
                user.groups.add(group)
                Profile.objects.create(user=user, role=role)
                logger.info(f"User {user.username} created with role {role} and profile.")
            except Exception as e:
                logger.error(f"Error saving user {user.username}: {str(e)}")
                raise
        return user

class JobPostingForm(forms.ModelForm):
    class Meta:
        model = JobPosting
        fields = ['title', 'description', 'location', 'salary']

class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['cover_letter', 'resume']

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['bio', 'location', 'resume', 'logo']