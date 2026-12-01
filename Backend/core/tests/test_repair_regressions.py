from types import SimpleNamespace
from unittest.mock import Mock, patch

from django.core.cache import caches
from django.test import SimpleTestCase, override_settings
from rest_framework.test import APIRequestFactory

from core.models import Application, News
from core.serializers import ApplicationTrackSerializer
from core.signals import clear_cache_on_content_update
from core.views import (
    ApplicationViewSet, IsAdminOnly, IsAdminOrReadOnly,
    NewsViewSet, TrainingPlanRecordViewSet, ListenerViewSet,
    get_all_data, share_news_preview, share_journal_preview, application_file,
)


@override_settings(CACHES={
    'default': {'BACKEND': 'django.core.cache.backends.locmem.LocMemCache', 'LOCATION': 'security-test'},
    'content': {'BACKEND': 'django.core.cache.backends.locmem.LocMemCache', 'LOCATION': 'content-test'},
})
class RepairRegressions(SimpleTestCase):
    def setUp(self):
        self.factory = APIRequestFactory()
        for alias in ('default', 'content'):
            caches[alias].clear()

    def user(self, staff=False, allowed=False):
        return SimpleNamespace(is_authenticated=True, is_active=True,
                               is_staff=staff, is_superuser=False,
                               has_perm=Mock(return_value=allowed))

    def test_regular_user_cannot_modify_training_plan(self):
        request = SimpleNamespace(method='DELETE', user=self.user())
        self.assertFalse(IsAdminOnly().has_permission(request, TrainingPlanRecordViewSet()))

    def test_staff_requires_correct_model_permission(self):
        user = self.user(staff=True)
        request = SimpleNamespace(method='PATCH', user=user)
        self.assertFalse(IsAdminOrReadOnly().has_permission(request, NewsViewSet()))
        user.has_perm.assert_called_once_with('core.change_news')
        user.has_perm.return_value = True
        self.assertTrue(IsAdminOrReadOnly().has_permission(request, NewsViewSet()))

    def test_listener_list_is_not_public(self):
        request = SimpleNamespace(method='GET', user=self.user())
        self.assertFalse(ListenerViewSet.permission_classes[0]().has_permission(request, ListenerViewSet()))

    def test_bulk_import_requires_add_and_change(self):
        user = self.user(staff=True)
        user.has_perm.side_effect = lambda permission: permission == 'core.add_listener'
        view = ListenerViewSet()
        view.action = 'bulk_import'
        self.assertFalse(IsAdminOnly().has_permission(SimpleNamespace(method='POST', user=user), view))

    def test_applicant_file_requires_authentication(self):
        response = application_file(self.factory.get('/api/application-files/test.pdf/'), filename='test.pdf')
        self.assertIn(response.status_code, (401, 403))

    def test_normalized_media_path_still_requires_authentication(self):
        from markaz_backend.urls import media_serve_fallback
        response = media_serve_fallback(self.factory.get('/media/test/'),
                                       'uploads/other/../application/test.pdf')
        self.assertIn(response.status_code, (401, 403))

    def test_content_save_keeps_security_locks(self):
        for key in ('login_lockout_test', 'vote_lock_1_test', 'throttle_anon_test'):
            caches['default'].set(key, True)
        caches['content'].set('page', True)
        clear_cache_on_content_update(News)
        self.assertIsNone(caches['content'].get('page'))
        for key in ('login_lockout_test', 'vote_lock_1_test', 'throttle_anon_test'):
            self.assertTrue(caches['default'].get(key))

    def test_tracking_fields_exclude_private_information(self):
        fields = set(ApplicationTrackSerializer().fields)
        self.assertEqual(fields, {'id', 'application_number', 'application_type',
                                 'application_type_display', 'status', 'status_display', 'created_at'})

    def test_tracking_requires_phone_and_exact_number(self):
        view = ApplicationViewSet.as_view({'post': 'track'})
        response = view(self.factory.post('/api/applications/track/', {'q': 'MO-2026-0001'}, format='json'))
        self.assertEqual(response.status_code, 400)
        app = Application(pk=1, application_number='MO-2026-0001', phone='+998 90 123 45 67',
                          full_name='Private Name', application_type='professional_development', status='pending')
        with patch('core.views.Application.objects.filter') as query:
            query.return_value.first.return_value = app
            wrong = view(self.factory.post('/api/applications/track/',
                         {'q': 'MO-2026-0001', 'phone': '901234568'}, format='json'))
            self.assertEqual(wrong.data, [])
            correct = view(self.factory.post('/api/applications/track/',
                           {'q': 'MO-2026-0001', 'phone': '901234567'}, format='json'))
            self.assertEqual(correct.status_code, 200)
            self.assertEqual(len(correct.data), 1)
            self.assertNotIn('full_name', correct.data[0])
            self.assertEqual(correct['Cache-Control'], 'no-store')
            query.assert_called_with(application_number='MO-2026-0001')

    def test_private_lists_are_empty_without_database_queries(self):
        response = get_all_data(self.factory.get('/api/all-data/?sections=listeners,applications,appeals'))
        self.assertEqual(response.data, {'listeners': [], 'applications': [], 'appeals': []})

    def test_preview_requires_active_content(self):
        from django.http import Http404
        for view in (share_news_preview, share_journal_preview):
            with patch('core.views.get_object_or_404', side_effect=Http404) as lookup:
                response = view(self.factory.get('/api/s/news/1/'), pk=1)
                self.assertEqual(response.status_code, 404)
                self.assertTrue(lookup.call_args.kwargs['is_active'])
