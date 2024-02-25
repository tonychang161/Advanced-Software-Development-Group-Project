from django.db import models
from django.dispatch import receiver
from allauth.account.signals import user_signed_up

@receiver(user_signed_up)
def populate_profile(request, user, **kwargs):
    user.first_name = request.POST.get('first_name', '')
    user.last_name = request.POST.get('last_name', '')
    user.save()
