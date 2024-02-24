from allauth.socialaccount.adapter import DefaultSocialAccountAdapter
from allauth.account.utils import perform_login
from allauth.account.models import EmailAddress

class CustomSocialAccountAdapter(DefaultSocialAccountAdapter):
    def save_user(self, request, sociallogin, form=None):
        user = super().save_user(request, sociallogin, form)
        # Example: Automatically confirm the email address for users registered via Google
        if sociallogin.account.provider == 'google':
            email_address = user.email
            email, created = EmailAddress.objects.get_or_create(user=user, email=email_address)
            email.verified = True
            email.primary = True
            email.save()
        return user
