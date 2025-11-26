from django.urls import path
from .views import home, register, login_view, logout_view, dashboard, teacher_dashboard, institution_dashboard, profile_edit, post_job, apply_job, applicants_list, job_detail, chat_bot

urlpatterns = [
    path('', home, name='home'),
    path('register/', register, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('dashboard/', dashboard, name='dashboard'),
    path('teacher/dashboard/', teacher_dashboard, name='teacher_dashboard'),
    path('institution/dashboard/', institution_dashboard, name='institution_dashboard'),
    path('profile/edit/', profile_edit, name='profile_edit'),
    path('post_job/', post_job, name='post_job'),
    path('apply/<int:job_id>/', apply_job, name='apply_job'),
    path('job/<int:job_id>/', job_detail, name='job_detail'),
    path('job/<int:job_id>/applicants/', applicants_list, name='applicants_list'),
    path('chat_bot/', chat_bot, name='chat_bot'),
]