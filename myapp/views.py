from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.urls import reverse
from django.http import HttpResponseRedirect
import uuid
from myapp.s3bucket import upload
from myapp.models import ReportS3File
from myapp.forms import ReportForm
from django.contrib.admin.views.decorators import staff_member_required
from django.views.decorators.csrf import csrf_protect
from .models import Report, ReportS3File
from .s3bucket import upload, generate_presigned_url, delete_file
from .forms import ReportResolveForm


def welcome(request):
    if request.user.is_authenticated:
        return redirect('home')
    return render(request, 'welcome.html')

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

@staff_member_required
def report_detail(request, report_uuid):
    report = get_object_or_404(Report, report_uuid=report_uuid)
    if request.method == 'POST':
        form = ReportResolveForm(request.POST, instance=report)
        if form.is_valid():
            form.save()
            messages.success(request, 'Report updated successfully.')
            return redirect('report_detail', report_uuid=report_uuid)
    else:
        form = ReportResolveForm(instance=report)

    if report.status == 'New':
        report.status = 'In Progress'
        report.save()
    files = ReportS3File.objects.filter(report=report)
    presigned_urls = [(file, generate_presigned_url(file.s3_key)) for file in files]
    context = {
        'report': report,
        'presigned_urls': presigned_urls,
    }
    context['form'] = form
    return render(request, 'report_detail.html', context)

def view_reports(request):
    reports_with_files = []
    reports = Report.objects.all().order_by('-date_made')

    for report in reports:
        s3_files = report.s3_files.all()
        presigned_urls = [
            (file.s3_key.split('/')[-1], generate_presigned_url(file.s3_key))
            for file in s3_files
        ]
        reports_with_files.append({
            'report': report,
            'files': presigned_urls  # This could be an empty list if no files are associated
        })

    context = {
        'reports_with_files': reports_with_files
        }

    return render(request, 'view_reports.html', context)

def my_reports(request):
    reports_with_files = []
    user = request.user
    reports = Report.objects.filter(user=user).order_by('-date_made')

    for report in reports:
        s3_files = report.s3_files.all()
        presigned_urls = [
            (file.s3_key.split('/')[-1], generate_presigned_url(file.s3_key))
            for file in s3_files
        ]
        reports_with_files.append({
            'report': report,
            'files': presigned_urls  # This could be an empty list if no files are associated
        })

    context = {
        'reports_with_files': reports_with_files
        }

    return render(request, 'my_reports.html', context)


def delete_report(request, report_uuid):
    report = get_object_or_404(Report, report_uuid=report_uuid)
    
    # Delete associated S3 files
    for s3_file in report.s3_files.all():
        delete_file(s3_file.s3_key)
    
    report.delete()
    return HttpResponseRedirect(reverse('my_reports'))


def anonymous_home(request):
    if request.user.is_authenticated:
        return redirect('home')  # Redirect authenticated users to the main home page
    return render(request, 'anonymous_home.html')

def upload_success(request):
    return render(request, 'upload_success.html')

@csrf_protect
def report(request):
    if request.method == 'POST':
        print("Form is being submitted")
        form = ReportForm(request.POST, request.FILES, user=request.user)
        if form.is_valid():
            print("Form is valid")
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
                return HttpResponseRedirect(reverse("upload_success"))
    else:
        form = ReportForm(user=request.user)

    return render(request, "report.html", {'form': form})

@staff_member_required
def mark_as_resolved(request, report_uuid):
    report = get_object_or_404(Report, report_uuid=report_uuid)
    report.status = 'Resolved'
    report.save()
    return redirect('report_detail', report_uuid=report_uuid)
# from django.contrib.auth import logout

# def custom_logout(request):
#     logout(request)
#     return render(request, "account/logout.html")

# from django.shortcuts import redirect

# def direct_google_login(request):
#     # Redirect to the 'socialaccount_signup' URL for Google
#     return redirect('socialaccount_signup', sociallogin='google')
