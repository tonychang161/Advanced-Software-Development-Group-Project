from django import forms
from allauth.account.forms import SignupForm
from myapp.models import Report

class CustomSignupForm(SignupForm):
    first_name = forms.CharField(max_length=30, label='First Name')
    last_name = forms.CharField(max_length=30, label='Last Name')

    def save(self, request):
        user = super(CustomSignupForm, self).save(request)
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        print(user.password)
        user.save()
        return user
    

class ReportForm(forms.ModelForm):
    allow_public_view = forms.BooleanField(required=False, label='Allow public viewing of this report')

    class Meta:
        model = Report
        fields = ['description', 'allow_public_view']
        widgets = {
            'description' : forms.Textarea(attrs={'maxlength': '300'}),
        }

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)

    def save(self, commit=True):
        instance = super().save(commit=False)

        if self.user and self.user.is_authenticated:
            instance.user = self.user
        else:
            instance.user = None

        if commit:
            instance.save()
        return instance
    
    # def clean_file(self):
    #     file = self.cleaned_data.get('file', False)
    #     if file:
    #         if file.size > 10*1024*1024:
    #             raise forms.ValidationError("File size is too large ( > 10MB ).")
    #         if not file.content_type in ['text/plain', 'application/pdf', 'image/jpeg']:
    #             raise forms.ValidationError("File type is not supported.")
    #         return file
    #     else:
    #         raise forms.ValidationError("Couldn't read uploaded file.")

class ReportResolveForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super(ReportResolveForm, self).__init__(*args, **kwargs)
        self.fields['status'].choices = [
            choice for choice in self.fields['status'].choices if choice[0] != 'new'
        ]
    class Meta:
        model = Report
        fields = ['status', 'notes']
        widgets = {
            'status': forms.Select(),
            'notes': forms.Textarea(attrs={'rows': 4}),
        }