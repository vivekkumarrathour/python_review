from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import User, ProfessionalProfile

@receiver(post_save, sender=User)
def create_professional_profile(sender, instance, created, **kwargs):
    if created and instance.role == User.Role.PROFESSIONAL:
        ProfessionalProfile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_professional_profile(sender, instance, **kwargs):
    if instance.role == User.Role.PROFESSIONAL and hasattr(instance, 'professional_profile'):
        instance.professional_profile.save()
