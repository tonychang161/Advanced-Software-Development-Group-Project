from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Report, ReportS3File
from .forms import CustomSignupForm

class ReportModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testUsr', password='12345')
        self.report = Report.objects.create(description="Test description, there is a hacker in my company.", user=self.user, status='new', allow_public_view=True
                                            )

    def test_report_initial(self):
        self.assertEqual(self.report.status, 'new')
        self.assertTrue(self.report.allow_public_view)
        self.assertEqual(self.report.user.username, 'testUsr')

    def test_report_status_viewed(self):
        self.report.status = 'in_progress'
        self.report.save()
        in_progress_report = Report.objects.get(id=self.report.id)
        self.assertEqual(in_progress_report.status, 'in_progress')

    def test_report_status_resolved(self):
        self.report.status = 'resolved'
        self.report.notes = 'report has been resolved.'
        self.report.save()
        resolved_report = Report.objects.get(id=self.report.id)
        self.assertEqual(resolved_report.status, 'resolved')
        self.assertEqual(resolved_report.notes, 'report has been resolved.')

    def test_report_public_view_toggle(self):
        self.report.allow_public_view = False
        self.report.save()
        private_report = Report.objects.get(id=self.report.id)
        self.assertFalse(private_report.allow_public_view)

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

class HomePageTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='user', password='testpassword123')
        self.admin_user = User.objects.create_superuser(username='admin', password='admin', email='admin@test.com')

    def test_home_page_for_anon_user(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 302)

    def test_home_page_for_regular_user(self):
        self.client.login(username='user', password='testpassword123')
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)

    def test_home_page_for_admin_user(self):
        self.client.login(username='admin', password='admin')
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)

    def test_admin_home_access_for_admin_user(self):
        self.client.login(username='admin', password='admin')
        response = self.client.get(reverse('admin_home'))
        self.assertEqual(response.status_code, 200)

    def test_admin_home_access_for_regular_user(self):
        self.client.login(username='user', password='testpassword123')
        response = self.client.get(reverse('admin_home'))
        self.assertEqual(response.status_code, 302)

    def test_admin_home_access_for_anon_user(self):
        response = self.client.get(reverse('admin_home'))
        self.assertEqual(response.status_code, 302)


class ReportDetailViewTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testUsr2', password='123456')
        self.client.login(username='testUsr2', password='123456')
        self.report = Report.objects.create(description="Spooky hacker, please be careful.", user=self.user, status='new')

    def test_create_report_view(self):
        response = self.client.post(reverse('report'), {'description': 'Spooky hacker, please be careful.','status': 'new','allow_public_view': True}
                                    )
        self.assertEqual(response.status_code, 302)

    def test_view_reports(self):
        response = self.client.get(reverse('view_reports'))
        self.assertEqual(response.status_code, 302)

    def test_view_report_detail(self):
        response = self.client.get(reverse('report_detail', kwargs={'report_uuid': self.report.report_uuid}))
        self.assertEqual(response.status_code, 302)

    def test_delete_report_view(self):
        response = self.client.post(reverse('delete_report', kwargs={'report_uuid': self.report.report_uuid}))
        self.assertEqual(response.status_code, 302)
        self.assertRaises(Report.DoesNotExist, Report.objects.get, id=self.report.id)

class ReportLikeTests(TestCase):
    def setUp(self):
        self.user1 = User.objects.create_user(username='likeUsr1', password='123')
        self.user2 = User.objects.create_user(username='liekUsr2', password='123')
        self.report = Report.objects.create(description="HELP MY COMPANY IS LEAKING DATA", user=self.user1, allow_public_view=True
                                            )
        self.report.likes.add(self.user2)

    def test_like_report(self):  
        self.assertEqual(self.report.likes.count(), 1) 

class FeedViewTests(TestCase):
    def setUp(self):
        self.user1 = User.objects.create_user(username='feedUser1', password='123')

        self.public_report = Report.objects.create(description="pub report", user=self.user1, allow_public_view=True, status = 'resolved'
                                                   )
        self.private_report = Report.objects.create(description="priv report", user=self.user1, allow_public_view=False, status = 'resolved'
                                                    )

    def test_feed(self):
        self.client.login(username='feedUser1', password='123')
        response = self.client.get(reverse('feed'))
        self.assertEqual(response.status_code, 200)

        self.assertContains(response, "pub report")
        self.assertNotContains(response, "priv report")  

class ResourcesViewTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='resourcesUser1', password='123')

    def test_resources_page_regular(self):
        self.client.login(username='resourcesUser1', password='123')
        response = self.client.get(reverse('resources'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "AI Ethics & Cybersecurity Resources")

    def test_resources_page_anon(self):
        response = self.client.get(reverse('resources'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "AI Ethics & Cybersecurity Resources")