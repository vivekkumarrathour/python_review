import os
import django
import sys

# Set up Django environment
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'urbano_project.settings')
django.setup()

from core.models import ServiceCategory, User, ProfessionalProfile

def create_sample_data():
    print("Creating sample service categories...")
    
    # Categories
    categories = [
        {'name': 'Cleaning', 'description': 'Deep home and office cleaning services.'},
        {'name': 'Electrician', 'description': 'Wiring, repairs, and appliance installation.'},
        {'name': 'Plumbing', 'description': 'Leak repair, pipe fitting, and bathroom fixtures.'},
        {'name': 'Tutoring', 'description': 'Academic and skill-based learning sessions.'},
        {'name': 'Painting', 'description': 'Interior and exterior house painting.'},
        {'name': 'Carpentry', 'description': 'Custom furniture, repairs, and woodwork.'},
    ]

    for cat_data in categories:
        ServiceCategory.objects.get_or_create(
            name=cat_data['name'],
            defaults={'description': cat_data['description']}
        )
        print(f" - {cat_data['name']} category checked/created.")

    print("\nCreating some sample verified professionals...")
    
    # Get categories to assign
    cleaning = ServiceCategory.objects.get(name='Cleaning')
    electrician = ServiceCategory.objects.get(name='Electrician')
    plumbing = ServiceCategory.objects.get(name='Plumbing')
    
    # Create Professionals (will trigger signals to create profiles)
    pro1, created1 = User.objects.get_or_create(username='maria_clean', defaults={
        'first_name': 'Maria', 'last_name': 'Santos', 'email': 'maria@example.com', 'role': User.Role.PROFESSIONAL
    })
    if created1: pro1.set_password('password123'); pro1.save()

    pro2, created2 = User.objects.get_or_create(username='john_sparks', defaults={
        'first_name': 'John', 'last_name': 'Doe', 'email': 'john@example.com', 'role': User.Role.PROFESSIONAL
    })
    if created2: pro2.set_password('password123'); pro2.save()

    pro3, created3 = User.objects.get_or_create(username='pete_pipes', defaults={
        'first_name': 'Peter', 'last_name': 'Parker', 'email': 'peter@example.com', 'role': User.Role.PROFESSIONAL
    })
    if created3: pro3.set_password('password123'); pro3.save()

    # Update their profiles
    print("Updating profile details...")
    if hasattr(pro1, 'professional_profile'):
        pro1.professional_profile.service_category = cleaning
        pro1.professional_profile.experience_years = 5
        pro1.professional_profile.hourly_rate = 25.00
        pro1.professional_profile.bio = "Expert cleaner with 5 years of experience in deep residential cleaning."
        pro1.professional_profile.is_verified = True
        pro1.professional_profile.save()

    if hasattr(pro2, 'professional_profile'):
        pro2.professional_profile.service_category = electrician
        pro2.professional_profile.experience_years = 10
        pro2.professional_profile.hourly_rate = 45.00
        pro2.professional_profile.bio = "Certified electrician handling all residential wiring and repairs safely."
        pro2.professional_profile.is_verified = True
        pro2.professional_profile.save()

    if hasattr(pro3, 'professional_profile'):
        pro3.professional_profile.service_category = plumbing
        pro3.professional_profile.experience_years = 8
        pro3.professional_profile.hourly_rate = 40.00
        pro3.professional_profile.bio = "Fast and reliable plumber for leaks, installations, and emergencies."
        pro3.professional_profile.is_verified = True
        pro3.professional_profile.save()

    print("\nSample operations complete! Refresh your browser.")

if __name__ == '__main__':
    create_sample_data()
