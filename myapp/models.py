from django.db import models
from django.dispatch import receiver
from allauth.account.signals import user_signed_up
from django.contrib.auth.models import User

@receiver(user_signed_up)
def populate_profile(request, user, **kwargs):
    sociallogin = kwargs.get('sociallogin', None)
    if sociallogin:
        # Assuming sociallogin.account.extra_data contains the necessary info
        user.username = user.email
        user.first_name = sociallogin.account.extra_data.get('first_name', user.first_name)
        user.last_name = sociallogin.account.extra_data.get('last_name', user.last_name)
        user.save()