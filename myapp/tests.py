from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Report, ReportS3File
import uuid
class ReportModelTest(TestCase):
    def test_create_report(self):
        description = "desc"
        report = Report.objects.create(description=description)
        self.assertTrue(isinstance(report, Report))
        self.assertEqual(report.description, description)
        self.assertIsNotNone(report.report_uuid)

class ReportS3FileModelTest(TestCase):
    def setUp(self):
        self.report = Report.objects.create(description="desc")

    def test_create_report_for_s3(self):
        s3_key = "example/test/location"
        report_s3_file = ReportS3File.objects.create(report=self.report, s3_key=s3_key)
        self.assertTrue(isinstance(report_s3_file, ReportS3File))
        self.assertEqual(report_s3_file.s3_key, s3_key)
        self.assertEqual(report_s3_file.report, self.report)

class HomePageTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='user', password='testpassword123')

    def test_home_page_for_logged_in_user(self):
        self.client.login(username='user', password='testpassword123')
        response = self.client.get(reverse('home'))  # Make sure 'home' is the correct name for your home view
        self.assertEqual(response.status_code, 200)