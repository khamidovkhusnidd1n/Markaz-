import json
from io import BytesIO
from unittest.mock import patch

from django.test import TestCase
from django.utils import timezone

from core.models import AntiCorruptionPost, Department, DepartmentPost, News


class _FakeResponse:
    def __init__(self, payload):
        self._data = json.dumps(payload).encode('utf-8')

    def read(self):
        return self._data


class AutoTranslationTests(TestCase):
    def test_news_department_and_anticorruption_posts_auto_translate_and_chunk(self):
        called_urls = []

        def fake_urlopen(req, timeout=5):
            url = req.full_url
            called_urls.append(url)
            if 'tl=ru' in url:
                return _FakeResponse([[['RU tarjima', 'source']]])
            return _FakeResponse([[['EN translation', 'source']]])

        long_html = '<p>' + ('Badiiy akademiya yangiliklari va tadbirlari. ' * 80) + '</p>'

        with patch.dict('os.environ', {'ALLOW_TEST_TRANSLATION': '1'}), patch('urllib.request.urlopen', side_effect=fake_urlopen):
            news = News.objects.create(
                title="Yangi ko'rgazma ochildi",
                content=long_html,
            )
            self.assertEqual(news.title_ru, 'RU tarjima')
            self.assertEqual(news.title_en, 'EN translation')
            self.assertTrue(news.content_ru.startswith('RU tarjima'))
            self.assertTrue(news.content_en.startswith('EN translation'))
            # Long content (> 2500 chars) must be chunked into multiple requests
            self.assertGreater(len(called_urls), 4)

            # Manual translations must NOT be overwritten
            news_manual = News.objects.create(
                title="Maxsus xabar",
                title_ru="Qo'lda RU",
                title_en="",
                content="Qisqa matn",
            )
            self.assertEqual(news_manual.title_ru, "Qo'lda RU")
            self.assertEqual(news_manual.title_en, 'EN translation')

            dept = Department.objects.create(name="AKT bo'limi")
            dept_post = DepartmentPost.objects.create(
                department=dept,
                title="Yangi tizim",
                content="<p>Tizim ishga tushdi</p>",
            )
            self.assertEqual(dept_post.title_ru, 'RU tarjima')
            self.assertEqual(dept_post.content_en, 'EN translation')

            ac_post = AntiCorruptionPost.objects.create(
                title="Tadbir",
                content="Hisobot matni",
                date=timezone.now().date(),
            )
            self.assertEqual(ac_post.title_ru, 'RU tarjima')
            self.assertEqual(ac_post.content_en, 'EN translation')
