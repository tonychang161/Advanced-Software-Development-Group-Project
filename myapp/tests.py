from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Report, ReportS3File
from .forms import CustomSignupForm

class ReportModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = User.objects.create_user(username='abcd', password='abcd1234')
        cls.description = "Example desc."
        cls.report = Report.objects.create(description=cls.description, user=cls.user)

    def test_report_creation(self):
        self.assertTrue(isinstance(self.report, Report))
        self.assertEqual(self.report.description, self.description)
        self.assertEqual(self.report.user, self.user)

class ReportS3FileModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='abc', password='abc123')
        self.report = Report.objects.create(description="Example desc. 2", user=self.user)
        self.s3_key = "test/filepath"
        self.report_s3_file = ReportS3File.objects.create(report=self.report, s3_key=self.s3_key)

    def test_report_s3_file_creation(self):
        self.assertTrue(isinstance(self.report_s3_file, ReportS3File))
        self.assertEqual(self.report_s3_file.s3_key, self.s3_key)
        self.assertEqual(self.report_s3_file.report, self.report)

class CustomSignupFormTest(TestCase):
    def test_form_saves_with_custom_fields(self):
        form_data = {
            'username': 'testuser',
            'password1': 'djasjdklalskj',
            'password2': 'djasjdklalskj',
            'email': 'test@example.com',
            'first_name': 'Test',
            'last_name': 'User',
        }
        form = CustomSignupForm(data=form_data)
        self.assertTrue(form.is_valid())

class HomePageTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='user', password='testpassword123')

    def test_home_page_for_anon_user(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 302)

class ReportDetailViewTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='acbdef', password='abcdef123456')
        self.report = Report.objects.create(description="Example desc. 3", user=self.user)

    def test_report_detail_view(self):
        self.client.login(username='user3', password='testpassword123')
        response = self.client.get(reverse('report_detail', args=[self.report.report_uuid]))
        self.assertEqual(response.status_code, 302)
