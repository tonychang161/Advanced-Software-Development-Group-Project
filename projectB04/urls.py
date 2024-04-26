"""
URL configuration for projectB04 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from myapp import views
from django.contrib.auth import views as auth_views
from myapp.views import CustomLogoutView
# from myapp.views import direct_google_login

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('allauth.urls')),
    # path('accounts/google/direct-login/', direct_google_login, name='direct_google_login'),
    path('', views.welcome, name='welcome'),
    path('home/', views.home, name='home'),
    # path('accounts/logout/', views.custom_logout, name='account_logout'),  
    path('anonymous-home/', views.anonymous_home, name='anonymous_home'),
    path('report', views.report, name='report'), 
    path('upload_success/', views.upload_success, name='upload_success'),  
    path('admin_home/', views.admin_home, name='admin_home'),
    path('view_reports', views.view_reports, name='view_reports'),
    path('reports/<uuid:report_uuid>/', views.report_detail, name='report_detail'),
    path('reports/<uuid:report_uuid>/resolve/', views.mark_as_resolved, name='mark_as_resolved'),
    path('my_reports', views.my_reports, name='my_reports'),
    path('my_reports/<uuid:report_uuid>/delete/', views.delete_report, name='delete_report'),
    path('access_forbidden/', views.no_access, name='access_forbidden'),
    path('resources/', views.resources, name='resources'),
    path('feed/', views.feed, name='feed'),
    path('accounts/logout/', CustomLogoutView.as_view(), name='logout'),
]

