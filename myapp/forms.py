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
    file = forms.FileField(required=False, widget=forms.FileInput(attrs={'class': 'form-control'}))

    class Meta:
        model = Report
        fields = ['description']
        widgets = {
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
    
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
