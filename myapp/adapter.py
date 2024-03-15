from allauth.account.adapter import DefaultAccountAdapter
from django.contrib.auth.models import User
from allauth.socialaccount.adapter import DefaultSocialAccountAdapter
from django.contrib.auth.models import User
from allauth.account.models import EmailAddress

class CustomAccountAdapter(DefaultAccountAdapter):
    def generate_unique_username(self, text, number=None):
        username = text
        if number is not None:
            username = f"{text}{number}"
        if User.objects.filter(username=username).exists():
            return self.generate_unique_username(text, number=(number or 0) + 1 if number is not None else 1)
        return username
    
    def save_user(self, request, user, form, commit=True):
        user = super().save_user(request, user, form, commit=commit)
        first_name = form.cleaned_data.get('first_name')
        base_username = first_name.lower()
        user.username = self.generate_unique_username(base_username)
        user.set_password(form.cleaned_data['password1'])
        print(user.password)
        if commit:
            user.save()
        return user

class CustomSocialAccountAdapter(DefaultSocialAccountAdapter):
    def generate_unique_username(self, text, number=None):
        username = text
        if number is not None:
            username = f"{text}{number}"
        if User.objects.filter(username=username).exists():
            return self.generate_unique_username(text, number=(number or 0) + 1 if number is not None else 1)
        return username
    
    def save_user(self, request, sociallogin, form=None):
        user = super().save_user(request, sociallogin, form)
        
        if sociallogin.account.provider == 'google':
            base_username = user.email.split('@')[0]
            user.username = self.generate_unique_username(base_username.lower())
            
            first_name = sociallogin.account.extra_data.get('given_name', '')
            last_name = sociallogin.account.extra_data.get('family_name', '')
            user.first_name = first_name
            user.last_name = last_name
            
            user.save()
            
            email_address = user.email
            email, created = EmailAddress.objects.get_or_create(user=user, email=email_address)
            email.verified = True
            email.primary = True
            email.save()

        return user