from io import BytesIO
import openpyxl
from django.contrib.auth import get_user_model
from django.core.cache import caches
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import Client, TestCase, override_settings
from django.urls import reverse

from core.models import TrainingPlanRecord


def _build_xlsx_bytes(rows, sheet_name='Sheet1') -> bytes:
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = sheet_name
    for row in rows:
        ws.append(row)
    buf = BytesIO()
    wb.save(buf)
    buf.seek(0)
    return buf.read()


@override_settings(SECURE_SSL_REDIRECT=False)
class TrainingPlanMultiYearAdminTests(TestCase):
    def setUp(self):
        self.client = Client()
        for alias in ('default', 'content'):
            caches[alias].clear()
        User = get_user_model()
        self.superuser = User.objects.create_superuser(
            username='plan_admin',
            email='plan_admin@example.com',
            password='StrongTestPassword123!',
        )

    def test_2027_migration_backfill_and_public_schedule_api(self):
        count_2027 = TrainingPlanRecord.objects.filter(plan_year=2027, is_active=True).count()
        self.assertEqual(count_2027, 398)

        resp = self.client.get('/api/training-plan/schedule/')
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertGreaterEqual(len(data), 1)

        year_2027 = next((y for y in data if y['year'] == '2027'), None)
        self.assertIsNotNone(year_2027)
        self.assertEqual(year_2027['totalCount'], 398)
        self.assertEqual(len(year_2027['months']), 9)
        self.assertEqual([m['key'] for m in year_2027['months']], [
            'yanvar', 'fevral', 'mart', 'aprel', 'may', 'iyun', 'sentabr', 'oktabr', 'noyabr'
        ])

    def test_create_2028_record_invalidates_cache_and_updates_schedule_and_search(self):
        # Warm cache first
        warm = self.client.get('/api/training-plan/schedule/')
        self.assertEqual(warm.status_code, 200)

        rec = TrainingPlanRecord.objects.create(
            plan_year=2028,
            plan_month='mart',
            order=1,
            full_name='Toshmatov Alisher O‘ktam o‘g‘li',
            region='Toshkent shahar',
            workplace='Benkov rassomlik maktabi',
            course_name='Zamonaviy kulolchilik',
            status='Rejalashtirilgan',
        )
        self.assertEqual(rec.last_training_date, '2028-yil Mart')
        self.assertEqual(rec.region, 'Toşkent şahri')
        self.assertEqual(rec.full_name, 'Toşmatov Alişer Öktam öğli')

        resp = self.client.get('/api/training-plan/schedule/')
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual([y['year'] for y in data][:2], ['2028', '2027'])
        year_2028 = data[0]
        self.assertEqual(year_2028['totalCount'], 1)
        self.assertEqual(year_2028['months'][0]['key'], 'mart')
        trainee = year_2028['months'][0]['trainees'][0]
        self.assertEqual(trainee['regionKey'], 'tashkent_city')
        self.assertTrue(trainee['directionKey'].startswith('custom:'))
        self.assertEqual(trainee['courseNameUz'], 'Zamonaviy kulolçilik')

        # Verify search also finds the new 2028 trainee (classic and new alphabet)
        search_resp = self.client.get('/api/training-plan/search/?q=kulolchilik')
        self.assertEqual(search_resp.status_code, 200)
        results = search_resp.json()
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['full_name'], 'Toşmatov Alişer Öktam öğli')

    def test_admin_excel_import_for_2028_and_replace_year(self):
        self.client.force_login(self.superuser)
        import_url = reverse('admin:trainingplan_import_excel')

        xlsx_initial = _build_xlsx_bytes([
            ['Yil', 'Oy', "Yo'nalish", 'F.I.SH', 'Viloyat', 'Ish joyi'],
            [2027, 'Aprel', 'Dizayn', 'Rustamova Dilnoza', 'Samarqand', 'Samarqand 1-son BMSM'],
            [2027, 'May', 'Grafika', 'Karimov Bekzod', 'Andijon', 'Andijon 2-son BMSM'],
        ])
        upload_1 = SimpleUploadedFile(
            'plan_2028.xlsx',
            xlsx_initial,
            content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        )
        resp_1 = self.client.post(import_url, {
            'plan_year': '2028',
            'import_mode': 'append',
            'force_year': 'on',
            'excel_file': upload_1,
        })
        self.assertEqual(resp_1.status_code, 302)
        self.assertEqual(TrainingPlanRecord.objects.filter(plan_year=2028).count(), 2)
        self.assertEqual(TrainingPlanRecord.objects.filter(plan_year=2027).count(), 398)

        # Verify schedule endpoint refreshed immediately
        sched_1 = self.client.get('/api/training-plan/schedule/').json()
        self.assertEqual(sched_1[0]['year'], '2028')
        self.assertEqual(sched_1[0]['totalCount'], 2)

        # Now replace_year for 2028 and ensure 2027 remains 398 untouched
        xlsx_replace = _build_xlsx_bytes([
            ['№', 'F.I.Ş', 'Hududi', 'Iş joyi, taşkilot nomi', 'Yönaliş', 'Muddat'],
            ['2028-yil SENTABR'],
            ["Haykaltaroşlik (turlari böyiça) yönalişi"],
            [1, 'Рахмонова Наргиза', 'Buxoro', 'Buxoro 5-son BMSM', '', ''],
        ], sheet_name='JAMI (2-Ilova)')
        upload_2 = SimpleUploadedFile(
            'plan_2028_v2.xlsx',
            xlsx_replace,
            content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        )
        resp_2 = self.client.post(import_url, {
            'plan_year': '2028',
            'import_mode': 'replace_year',
            'force_year': 'on',
            'excel_file': upload_2,
        })
        self.assertEqual(resp_2.status_code, 302)
        self.assertEqual(TrainingPlanRecord.objects.filter(plan_year=2027).count(), 398)
        recs_2028 = list(TrainingPlanRecord.objects.filter(plan_year=2028))
        self.assertEqual(len(recs_2028), 1)
        self.assertEqual(recs_2028[0].plan_month, 'sentabr')
        self.assertEqual(recs_2028[0].full_name, 'Raxmonova Nargiza')
        self.assertEqual(recs_2028[0].course_name, 'Haykaltaroşlik (turlari böyiça)')

        sched_2 = self.client.get('/api/training-plan/schedule/').json()
        self.assertEqual(sched_2[0]['year'], '2028')
        self.assertEqual(sched_2[0]['totalCount'], 1)
        self.assertEqual(sched_2[0]['months'][0]['key'], 'sentabr')

    def test_calendar_admin_section_renders_and_imports_and_deletes_year(self):
        self.client.force_login(self.superuser)
        cal_url = reverse('admin:core_trainingplancalendar_changelist')
        resp_get = self.client.get(cal_url)
        self.assertEqual(resp_get.status_code, 200)
        self.assertContains(resp_get, 'tp-years-data')
        self.assertContains(resp_get, '2027')

        xlsx_bytes = _build_xlsx_bytes([
            ['Yil', 'Oy', "Yo'nalish", 'F.I.SH', 'Viloyat', 'Ish joyi'],
            [2029, 'Mart', "Dizayn (turlari bo'yicha)", 'Aliyev Vali', 'Toshkent shahri', '1-son BMSM'],
        ])
        upload = SimpleUploadedFile(
            'plan_2029.xlsx',
            xlsx_bytes,
            content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        )
        resp_post = self.client.post(cal_url, {
            'action': 'import_excel',
            'plan_year': '2029',
            'import_mode': 'replace_year',
            'force_year': 'on',
            'excel_file': upload,
        })
        self.assertEqual(resp_post.status_code, 302)
        self.assertEqual(TrainingPlanRecord.objects.filter(plan_year=2029).count(), 1)

        resp_del = self.client.post(cal_url, {
            'action': 'delete_year',
            'plan_year': '2029',
        })
        self.assertEqual(resp_del.status_code, 302)
        self.assertEqual(TrainingPlanRecord.objects.filter(plan_year=2029).count(), 0)
        self.assertEqual(TrainingPlanRecord.objects.filter(plan_year=2027).count(), 398)

    def test_calendar_admin_inline_status_update_and_public_api(self):
        self.client.force_login(self.superuser)
        rec = TrainingPlanRecord.objects.create(
            plan_year=2028,
            plan_month='yanvar',
            order=1,
            is_active=True,
            full_name='Karimov Sardor',
            region='Toshkent shahri',
            workplace='1-son BMSM',
            course_name="Dizayn (turlari bo'yicha)",
        )
        update_url = reverse('admin:trainingplan_calendar_update_status')

        # Update to moved with exact month and short note
        resp = self.client.post(
            update_url,
            data='{"record_id": %d, "attendance_status": "moved", "moved_to_year": 2028, "moved_to_month": "mart", "status_note": "Oilaviy sabab bilan"}' % rec.id,
            content_type='application/json',
        )
        self.assertEqual(resp.status_code, 200)
        body = resp.json()
        self.assertTrue(body['ok'])
        self.assertEqual(body['attendance_status'], 'moved')
        self.assertEqual(body['status_label'], "2028-yil Mart oyiga ko'chirildi")
        self.assertEqual(body['status_note'], 'Oilaviy sabab bilan')

        # Verify schedule API exposes status fields + moved-out in Yanvar + moved-in in Mart
        sched = self.client.get('/api/training-plan/schedule/').json()
        yr_2028 = next(y for y in sched if y['year'] == '2028')
        self.assertEqual(yr_2028['totalCount'], 1)
        jan_item = next(m for m in yr_2028['months'] if m['key'] == 'yanvar')['trainees'][0]
        self.assertEqual(jan_item['attendanceStatus'], 'moved')
        self.assertTrue(jan_item['isMovedOut'])
        self.assertFalse(jan_item['isMovedIn'])
        self.assertEqual(jan_item['statusLabel'], "2028-yil Mart oyiga ko'chirildi")
        self.assertEqual(jan_item['statusNote'], 'Oilaviy sabab bilan')

        mar_item = next(m for m in yr_2028['months'] if m['key'] == 'mart')['trainees'][0]
        self.assertEqual(mar_item['attendanceStatus'], 'moved_in')
        self.assertTrue(mar_item['isMovedIn'])
        self.assertFalse(mar_item['isMovedOut'])
        self.assertEqual(mar_item['statusLabel'], "2028-yil Yanvar oyidan ko'chirildi")
        self.assertEqual(mar_item['directionKey'], jan_item['directionKey'])

        # Verify search API exposes status fields
        search_res = self.client.get('/api/training-plan/search/?q=Karimov%20Sardor').json()
        found = next(item for item in search_res if item['id'] == rec.id)
        self.assertEqual(found['attendance_status'], 'moved')
        self.assertEqual(found['status_label'], "2028-yil Mart oyiga ko'chirildi")
        self.assertEqual(found['status_note'], 'Oilaviy sabab bilan')

        # Completing without MO certificate number must be rejected
        resp_missing_cert = self.client.post(
            update_url,
            data='{"record_id": %d, "attendance_status": "completed", "certificate_number": ""}' % rec.id,
            content_type='application/json',
        )
        self.assertEqual(resp_missing_cert.status_code, 400)

        # Completing with MO certificate number clears note, syncs Listener, verify endpoint, and stats
        resp_done = self.client.post(
            update_url,
            data='{"record_id": %d, "attendance_status": "completed", "certificate_number": "MO 009988", "status_note": "Ignored note"}' % rec.id,
            content_type='application/json',
        )
        self.assertEqual(resp_done.status_code, 200)
        done_body = resp_done.json()
        self.assertEqual(done_body['certificate_number'], '009988')
        self.assertEqual(done_body['status_note'], '')
        self.assertEqual(done_body['status_label'], 'Muvaffaqiyatli yakunladi (MO 009988)')

        verify_resp = self.client.get('/api/listeners/search/?series=MO&number=009988')
        self.assertEqual(verify_resp.status_code, 200)
        verify_json = verify_resp.json()
        self.assertTrue(verify_json['found'])
        self.assertTrue(verify_json['data']['is_verified'])
        self.assertEqual(verify_json['data']['full_name'], 'Karimov Sardor')
        self.assertEqual(verify_json['data']['series'], 'MO')
        self.assertEqual(verify_json['data']['number'], '009988')

        stats_resp = self.client.get('/api/statistics/').json()
        self.assertGreaterEqual(stats_resp['report_details']['completed_mo_count'], 1)
        row_2028 = next(r for r in stats_resp['yearly_data'] if str(r['year']) == '2028')
        self.assertGreaterEqual(row_2028['professional_development_count'], 1)

        # Reverting back to 'planned' must remove the synced MO Listener and decrement stats
        resp_revert = self.client.post(
            update_url,
            data='{"record_id": %d, "attendance_status": "planned", "status_note": ""}' % rec.id,
            content_type='application/json',
        )
        self.assertEqual(resp_revert.status_code, 200)
        verify_after = self.client.get('/api/listeners/search/?series=MO&number=009988').json()
        self.assertFalse(verify_after['found'])
        stats_after = self.client.get('/api/statistics/').json()
        self.assertEqual(stats_after['report_details']['completed_mo_count'], 0)
