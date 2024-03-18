from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.urls import reverse
from django.http import HttpResponseRedirect
import uuid
from myapp.s3bucket import upload
from myapp.models import ReportS3File
from myapp.forms import ReportForm
from django.contrib.admin.views.decorators import staff_member_required
from .models import Report, ReportS3File

@login_required
def home(request):
    # Get the user's first name and last name
    user_first_name = request.user.first_name
    user_last_name = request.user.last_name
    username = request.user.username

    # Prepare the context
    context = {
        'user_first_name': user_first_name,
        'user_last_name': user_last_name,
        'username': username,
        'user_email': request.user.email,
        'is_admin': request.user.is_staff
    }

    return render(request, 'myapp/home.html', context)

@staff_member_required
def admin_home(request):
    # reports = Report.objects.all().order_by('-id')  # Assuming you want the newest reports first
    # for report in reports:
    #     report.files = ReportS3File.objects.filter(report=report)
        
    # context = {
    #     'reports': reports,
    # }
    
    return render(request, 'admin_home.html')

def view_reports(request):
    # reports = Report.objects.all().order_by('-id')  # Assuming you want the newest reports first
    # for report in reports:
    #     report.files = ReportS3File.objects.filter(report=report)
        
    # context = {
    #     'reports': reports,
    # }
    # , context
    
    return render(request, 'view_reports.html')

def anonymous_home(request):
    if request.user.is_authenticated:
        return redirect('home')  # Redirect authenticated users to the main home page
    return render(request, 'anonymous_home.html')

def upload_success(request):
    return render(request, 'upload_success.html')

def report(request):
    if request.method == 'POST':
        form = ReportForm(request.POST, request.FILES)
        if form.is_valid():
            report_instance = form.save(commit=False)
            report_instance.description = form.cleaned_data["description"]
            report_instance.save()

            upload_success = True
            for file in request.FILES.getlist("files"):
                file_name = str(file)
                file_name = f"{uuid.uuid4().hex[:8]}{file_name}"
                key = f"uploads/{report_instance.report_uuid}/{file_name}"
                if upload(file, key):
                    print(f"Upload success: {key}")
                    ReportS3File.objects.create(report=report_instance,
                                                s3_key=key)
                else:
                    print(f"Upload failed for {key}")
                    upload_success = False
                    break

            if not upload_success:
                print("Upload of one or more files failed. Report not saved.")
                report_instance.delete()
            else:
                return HttpResponseRedirect(reverse("app:upload_success"))
    else:
        form = ReportForm()

    return render(request, "report.html", {'form': form})
# from django.contrib.auth import logout

# def custom_logout(request):
#     logout(request)
#     return render(request, "account/logout.html")

# from django.shortcuts import redirect

# def direct_google_login(request):
#     # Redirect to the 'socialaccount_signup' URL for Google
#     return redirect('socialaccount_signup', sociallogin='google')
