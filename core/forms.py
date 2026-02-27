from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Booking, Review, ProfessionalProfile

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + ('email', 'role',)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # We don't want admins created via signup form
        self.fields['role'].choices = [
            (User.Role.USER, 'User'),
            (User.Role.PROFESSIONAL, 'Professional')
        ]

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['date_requested', 'notes']
        widgets = {
            'date_requested': forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'comment']
        widgets = {
            'rating': forms.Select(attrs={'class': 'form-select'}),
            'comment': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

class ProfessionalProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = ProfessionalProfile
        fields = ['service_category', 'experience_years', 'bio', 'hourly_rate']
        widgets = {
            'service_category': forms.Select(attrs={'class': 'form-select'}),
            'experience_years': forms.NumberInput(attrs={'class': 'form-control'}),
            'bio': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'hourly_rate': forms.NumberInput(attrs={'class': 'form-control'}),
        }
