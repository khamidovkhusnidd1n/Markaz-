from django.core.cache import caches
from django.core.management.base import BaseCommand

from core.models import (
    AntiCorruptionContent,
    AntiCorruptionDocument,
    AntiCorruptionPost,
    AppContent,
    ArtGalleryItem,
    Course,
    Department,
    DepartmentPost,
    DepartmentTask,
    Document,
    GalleryItem,
    InternationalProject,
    InternationalSettings,
    JournalSettings,
    News,
    NewsCategory,
    Pedagogue,
    PedagogueProject,
    Personnel,
    Teacher,
)


TRANSLATABLE_MODELS = [
    (News, ['title', 'content']),
    (NewsCategory, ['name']),
    (GalleryItem, ['title', 'description']),
    (ArtGalleryItem, ['title', 'description']),
    (Teacher, ['position', 'degree', 'title', 'awards', 'biography']),
    (Personnel, ['position', 'duties', 'biography']),
    (Course, ['title', 'description', 'target_audience', 'curriculum']),
    (Document, ['title']),
    (AppContent, ['history', 'structure', 'student_notes', 'site_name']),
    (JournalSettings, ['article_rules_text', 'about_journal']),
    (InternationalSettings, ['hero_title', 'hero_description', 'about_text']),
    (InternationalProject, ['title', 'description']),
    (Department, ['name', 'description', 'detail_text']),
    (DepartmentTask, ['title', 'task_text']),
    (DepartmentPost, ['title', 'content']),
    (Pedagogue, ['full_name', 'bio']),
    (PedagogueProject, ['title', 'description']),
    (AntiCorruptionContent, ['title', 'intro_text', 'policy_goals', 'officer_name', 'officer_position']),
    (AntiCorruptionDocument, ['title', 'description', 'content']),
    (AntiCorruptionPost, ['title', 'content']),
]


class Command(BaseCommand):
    help = "Translate any records that are missing _ru or _en translations."

    def handle(self, *args, **options):
        updated_total = 0
        for model_cls, fields in TRANSLATABLE_MODELS:
            for obj in model_cls.objects.all():
                missing = any(
                    getattr(obj, f, '')
                    and hasattr(obj, f'{f}_{lang}')
                    and not (getattr(obj, f'{f}_{lang}', '') or '').strip()
                    for f in fields
                    for lang in ('ru', 'en')
                )
                if missing:
                    obj.save()
                    updated_total += 1
        caches['content'].clear()
        self.stdout.write(self.style.SUCCESS(f"Translated {updated_total} record(s)."))
