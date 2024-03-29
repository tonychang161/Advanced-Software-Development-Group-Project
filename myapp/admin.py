from typing import Any
from django.contrib import admin
from django.http.request import HttpRequest
from .models import Report, ReportS3File


class ReportS3FileInline(admin.TabularInline):
    model = ReportS3File
    extra = 0


class ReportAdmin(admin.ModelAdmin):
    inlines = [
        ReportS3FileInline,
    ]

    def changeform_view(self, request, object_id = None, form_url = '', extra_context = None):
        if object_id:
            report = Report.objects.get(pk = object_id)
            if report.status == 'new':
                report.status = 'in_progress'
                report.save()
        return super().changeform_view(request, object_id, form_url, extra_context)


admin.site.register(Report, ReportAdmin)
