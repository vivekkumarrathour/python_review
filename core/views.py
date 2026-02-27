from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import User, ProfessionalProfile, ServiceCategory, Booking, Review
from .forms import CustomUserCreationForm, BookingForm, ReviewForm, ProfessionalProfileUpdateForm

def home(request):
    categories = ServiceCategory.objects.all()
    # Get some verified professionals to show on home page
    professionals = ProfessionalProfile.objects.filter(is_verified=True)[:6]
    return render(request, 'core/home.html', {'categories': categories, 'professionals': professionals})

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = CustomUserCreationForm()
    return render(request, 'core/register.html', {'form': form})

def professional_list(request):
    category_id = request.GET.get('category')
    if category_id:
        professionals = ProfessionalProfile.objects.filter(service_category_id=category_id)
        current_category = get_object_or_404(ServiceCategory, id=category_id)
    else:
        professionals = ProfessionalProfile.objects.all()
        current_category = None
    
    categories = ServiceCategory.objects.all()
    return render(request, 'core/professional_list.html', {
        'professionals': professionals,
        'categories': categories,
        'current_category': current_category
    })

def professional_detail(request, pk):
    professional = get_object_or_404(ProfessionalProfile, pk=pk)
    reviews = Review.objects.filter(booking__professional=professional).order_by('-created_at')
    return render(request, 'core/professional_detail.html', {'professional': professional, 'reviews': reviews})

@login_required
def create_booking(request, pk):
    professional = get_object_or_404(ProfessionalProfile, pk=pk)
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.professional = professional
            booking.save()
            messages.success(request, 'Booking requested successfully!')
            return redirect('dashboard')
    else:
        form = BookingForm()
    return render(request, 'core/create_booking.html', {'form': form, 'professional': professional})

@login_required
def dashboard(request):
    if request.user.role == User.Role.PROFESSIONAL:
        profile = request.user.professional_profile
        bookings = Booking.objects.filter(professional=profile).order_by('-date_requested')
        return render(request, 'core/dashboard_professional.html', {'bookings': bookings, 'profile': profile})
    else:
        bookings = Booking.objects.filter(user=request.user).order_by('-date_requested')
        return render(request, 'core/dashboard_user.html', {'bookings': bookings})

@login_required
def update_profile(request):
    if request.user.role != User.Role.PROFESSIONAL:
        return redirect('home')
    
    profile = request.user.professional_profile
    if request.method == 'POST':
        form = ProfessionalProfileUpdateForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('dashboard')
    else:
        form = ProfessionalProfileUpdateForm(instance=profile)
    return render(request, 'core/update_profile.html', {'form': form})

@login_required
def change_booking_status(request, booking_id, status):
    booking = get_object_or_404(Booking, id=booking_id)
    if hasattr(request.user, 'professional_profile') and booking.professional == request.user.professional_profile:
        if status in dict(Booking.Status.choices):
            booking.status = status
            booking.save()
            messages.success(request, f'Booking status updated to {status}')
    return redirect('dashboard')

@login_required
def leave_review(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    if booking.status != Booking.Status.COMPLETED:
        messages.error(request, 'You can only review completed bookings.')
        return redirect('dashboard')
        
    if hasattr(booking, 'review'):
        messages.info(request, 'You already reviewed this booking.')
        return redirect('dashboard')

    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.booking = booking
            review.save()
            messages.success(request, 'Review submitted successfully!')
            return redirect('dashboard')
    else:
        form = ReviewForm()
    return render(request, 'core/leave_review.html', {'form': form, 'booking': booking})
