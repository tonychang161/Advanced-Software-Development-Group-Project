from django.contrib import admin
from .models import Report, ReportS3File


class ReportS3FileInline(admin.TabularInline):
    model = ReportS3File
    extra = 0


class ReportAdmin(admin.ModelAdmin):
    inlines = [
        ReportS3FileInline,
    ]


admin.site.register(Report, ReportAdmin)
