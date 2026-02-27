from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('professionals/', views.professional_list, name='professional_list'),
    path('professional/<int:pk>/', views.professional_detail, name='professional_detail'),
    path('professional/<int:pk>/book/', views.create_booking, name='create_booking'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/update/', views.update_profile, name='update_profile'),
    path('booking/<int:booking_id>/status/<str:status>/', views.change_booking_status, name='change_booking_status'),
    path('booking/<int:booking_id>/review/', views.leave_review, name='leave_review'),
]
