from django.contrib.auth import get_user_model
from django.test import Client, TestCase, override_settings
from django.urls import reverse

from core.models import Statistics, Teacher


@override_settings(SECURE_SSL_REDIRECT=False)
class TeacherStatisticsSyncTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.superuser = User.objects.create_superuser(
            username='teacher_admin',
            email='teacher_admin@example.com',
            password='StrongTestPassword123!',
        )
        self.client = Client()
        self.client.force_login(self.superuser)

        stats = Statistics.get_instance()
        stats.total_pedagogs = 33
        stats.professors = 13
        stats.dotsents = 15
        stats.academics = 5
        stats.potential = 88
        stats.save()

    def test_teacher_position_is_optional_in_admin_and_updates_stats(self):
        add_url = reverse('admin:core_teacher_add')
        resp = self.client.post(add_url, {
            'full_name': "G'afforova Mavlyuda Qurbonboyevna",
            'position': '',
            'degree': 'PhD',
            'title': 'Dotsent',
            'order': 1,
            'is_active': 'on',
        })
        self.assertEqual(resp.status_code, 302)

        teacher = Teacher.objects.get(full_name="G'afforova Mavlyuda Qurbonboyevna")
        self.assertEqual(teacher.position, '')

        stats = Statistics.get_instance()
        self.assertEqual(stats.total_pedagogs, 34)
        self.assertEqual(stats.dotsents, 16)
        self.assertEqual(stats.professors, 13)
        self.assertEqual(stats.potential, 88)

        # Updating title from Dotsent to Professor adjusts counts accurately
        teacher.title = 'Professor'
        teacher.save()
        stats.refresh_from_db()
        self.assertEqual(stats.dotsents, 15)
        self.assertEqual(stats.professors, 14)

        # Deactivating or deleting decrements back cleanly
        teacher.delete()
        stats.refresh_from_db()
        self.assertEqual(stats.total_pedagogs, 33)
        self.assertEqual(stats.professors, 13)
        self.assertEqual(stats.dotsents, 15)
