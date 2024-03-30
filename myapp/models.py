from django.db import models
from django.dispatch import receiver
from allauth.account.signals import user_signed_up
from django.contrib.auth.models import User
import uuid
import random

@receiver(user_signed_up)
def populate_profile(request, user, **kwargs):
    sociallogin = kwargs.get('sociallogin', None)
    if sociallogin:
        # Assuming sociallogin.account.extra_data contains the necessary info
        user.first_name = sociallogin.account.extra_data.get('first_name', user.first_name)
        user.last_name = sociallogin.account.extra_data.get('last_name', user.last_name)
        
        # Generate a username using the first_name and a sequence of 5 random digits
        random_digits = random.randint(10000, 99999)
        new_username = f"{user.first_name}{random_digits}"
        
        # Ensure the new username is unique
        while User.objects.filter(username=new_username).exists():
            random_digits = random.randint(10000, 99999)
            new_username = f"{user.first_name}{random_digits}"
        
        user.username = new_username
        
        user.save()



class Report(models.Model):
    STATUSES = (('new', 'New'), ('in_progress', 'In Progress'), ('resolved', 'Resolved'))
    
    user = models.ForeignKey(User, blank=True, null=True, on_delete=models.SET_NULL)
    report_uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    date_made = models.DateTimeField(auto_now_add=True)
    description = models.TextField(max_length=300)
    status = models.CharField(max_length=32, choices=STATUSES, default='New')
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        if self.user:
            return f"{self.user.username} Report {self.report_uuid}: {self.description[:50]}"
        return f"Anonymous Report {self.report_uuid}: {self.description[:50]}"
        


class ReportS3File(models.Model):
    report = models.ForeignKey(Report,
                               related_name='s3_files',
                               on_delete=models.CASCADE)
    s3_key = models.CharField(max_length=1024)

    def str(self):
        return f"S3 Key: {self.s3_key} for Report: {self.report.report_uuid}"