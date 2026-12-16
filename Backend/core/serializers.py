"""
DRF Serializers for the Educational Center Management System.
Cleaned up version without unnecessary URL fields.
"""
import logging
from rest_framework import serializers
from django.core.cache import cache
from .models import (
    News, NewsImage, NewsCategory, GalleryItem, GalleryImage, ArtGalleryItem, Appeal, Application, Listener, TrainingPlanRecord, Teacher, Personnel,
    Course, JournalIssue, Document, Statistics, YearlyStatistics,
    AppContent, AppHeroImage, JournalSettings, InternationalSettings, InternationalPartner,
    InternationalProject, InternationalProjectImage, InternationalMedia
)

logger = logging.getLogger(__name__)

# Language code mapping for deep-translator
LANG_MAP = {'ru': 'ru', 'en': 'en'}


import hashlib

def auto_translate(text, target_lang):
    """Translate text using Google Translate via deep-translator, with caching and circuit breaker."""
    if not text or not text.strip():
        return text
    # If Google translation has failed recently, skip immediately to prevent HTTP timeouts
    circuit_key = f"tr_circuit_open:{target_lang}"
    if cache.get(circuit_key):
        return text

    # Only translate first 4000 chars to avoid issues
    text_to_translate = text[:4000]
    md5_hash = hashlib.md5(text_to_translate.encode('utf-8')).hexdigest()
    cache_key = f"tr:{target_lang}:{md5_hash}"
    cached = cache.get(cache_key)
    if cached:
        return cached
    try:
        from deep_translator import GoogleTranslator
        result = GoogleTranslator(source='uz', target=LANG_MAP.get(target_lang, target_lang)).translate(text_to_translate)
        if result:
            cache.set(cache_key, result, 60 * 60 * 24 * 7)  # Cache for 7 days
            return result
    except Exception as e:
        logger.warning("Translation failed for lang=%s: %s", target_lang, e)
        # Open circuit for 5 minutes so subsequent fields don't wait on Google Translate timeout
        cache.set(circuit_key, True, 300)
    return text


def get_translated(obj, field, lang):
    """Return translated field value if available, else auto-translate via Google."""
    if lang and lang != 'uz':
        # 1. Check if manual translation exists in DB
        translated = getattr(obj, f'{field}_{lang}', '') or ''
        if translated.strip():
            return translated
        # 2. If requesting English but english is empty, check russian as secondary fallback before auto-translate
        # 3. Auto-translate the original text
        original = getattr(obj, field, '') or ''
        if original.strip():
            try:
                res = auto_translate(original, lang)
                return res if res else original
            except Exception:
                return original
    return getattr(obj, field, '') or ''


class NewsCategorySerializer(serializers.ModelSerializer):
    name_translated = serializers.SerializerMethodField()

    class Meta:
        model = NewsCategory
        fields = ['id', 'name', 'name_translated', 'name_ru', 'name_en', 'slug', 'order', 'is_active', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_name_translated(self, obj):
        return get_translated(obj, 'name', self.context.get('lang', 'uz'))


class NewsImageSerializer(serializers.ModelSerializer):
    """Serializer for NewsImage model."""
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = NewsImage
        fields = ['id', 'image', 'image_url', 'order']
        read_only_fields = ['id']

    def get_image_url(self, obj):
        request = self.context.get('request')
        if obj.image:
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return None


class NewsSerializer(serializers.ModelSerializer):
    """Serializer for News model with inline images."""
    images = NewsImageSerializer(many=True, read_only=True)
    image_url = serializers.SerializerMethodField()
    category_name = serializers.CharField(source='category.name', read_only=True)
    category_id = serializers.IntegerField(source='category.id', read_only=True)
    title_translated = serializers.SerializerMethodField()
    content_translated = serializers.SerializerMethodField()

    class Meta:
        model = News
        fields = [
            'id', 'title', 'title_ru', 'title_en', 'title_translated',
            'category', 'category_id', 'category_name',
            'content', 'content_ru', 'content_en', 'content_translated',
            'images', 'image_url', 'views_count',
            'is_important', 'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_image_url(self, obj):
        """Return first image URL for backwards compatibility."""
        request = self.context.get('request')
        first_image = obj.images.first()
        if first_image and first_image.image:
            if request:
                return request.build_absolute_uri(first_image.image.url)
            return first_image.image.url
        return None

    def get_title_translated(self, obj):
        return get_translated(obj, 'title', self.context.get('lang', 'uz'))

    def get_content_translated(self, obj):
        return get_translated(obj, 'content', self.context.get('lang', 'uz'))


class NewsCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating News with images."""

    class Meta:
        model = News
        fields = ['id', 'title', 'category', 'content', 'is_important', 'is_active']
        read_only_fields = ['id']


class GalleryImageSerializer(serializers.ModelSerializer):
    """Serializer for GalleryImage model - individual gallery images."""
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = GalleryImage
        fields = ['id', 'image', 'image_url', 'order']
        read_only_fields = ['id']

    def get_image_url(self, obj):
        request = self.context.get('request')
        if obj.image:
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return None


class GalleryItemSerializer(serializers.ModelSerializer):
    """Serializer for GalleryItem model - album with multiple images."""
    cover_image_url = serializers.SerializerMethodField()
    images = GalleryImageSerializer(many=True, read_only=True)

    class Meta:
        model = GalleryItem
        fields = [
            'id', 'title', 'cover_image', 'cover_image_url', 'images',
            'order', 'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_cover_image_url(self, obj):
        request = self.context.get('request')
        if obj.cover_image:
            if request:
                return request.build_absolute_uri(obj.cover_image.url)
            return obj.cover_image.url
        return None


class ListenerSerializer(serializers.ModelSerializer):
    """Serializer for Listener model with MO/QT types."""
    record_type_display = serializers.CharField(
        source='get_record_type_display',
        read_only=True
    )

    class Meta:
        model = Listener
        fields = [
            'id', 'record_type', 'record_type_display', 'full_name',
            'workplace', 'course_type', 'series', 'number', 'duration',
            'is_verified', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
        extra_kwargs = {
            'series': {'required': False, 'allow_blank': True},
        }


class PublicCertificateVerifySerializer(serializers.ModelSerializer):
    """Minimal public serializer for certificate verification (no internal IDs, workplace, or timestamps)."""
    record_type_display = serializers.CharField(source='get_record_type_display', read_only=True)

    class Meta:
        model = Listener
        fields = [
            'record_type', 'record_type_display', 'full_name',
            'course_type', 'series', 'number', 'duration', 'is_verified',
        ]
        read_only_fields = fields


class ListenerBulkImportSerializer(serializers.Serializer):
    """Serializer for bulk importing listeners from Excel."""
    file = serializers.FileField()
    record_type = serializers.ChoiceField(choices=[
        ('MO', 'Malaka oshirish (MO)'),
        ('QT', 'Qayta tayyorlash (QT)'),
    ])


class TrainingPlanRecordSerializer(serializers.ModelSerializer):
    status_label = serializers.SerializerMethodField()

    class Meta:
        model = TrainingPlanRecord
        fields = '__all__'

    def get_status_label(self, obj):
        return obj.get_status_display_uz()


class TeacherSerializer(serializers.ModelSerializer):
    """Serializer for Teacher model - simplified."""
    photo_url = serializers.SerializerMethodField()
    position_translated = serializers.SerializerMethodField()
    degree_translated = serializers.SerializerMethodField()
    title_translated = serializers.SerializerMethodField()
    awards_translated = serializers.SerializerMethodField()
    biography_translated = serializers.SerializerMethodField()

    class Meta:
        model = Teacher
        fields = [
            'id', 'full_name',
            'position', 'position_ru', 'position_en', 'position_translated',
            'degree', 'degree_ru', 'degree_en', 'degree_translated',
            'title', 'title_ru', 'title_en', 'title_translated',
            'awards', 'awards_ru', 'awards_en', 'awards_translated',
            'biography', 'biography_ru', 'biography_en', 'biography_translated',
            'photo', 'photo_url', 'order', 'is_active',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_photo_url(self, obj):
        request = self.context.get('request')
        if obj.photo:
            if request:
                return request.build_absolute_uri(obj.photo.url)
            return obj.photo.url
        return None

    def get_position_translated(self, obj):
        return get_translated(obj, 'position', self.context.get('lang', 'uz'))

    def get_degree_translated(self, obj):
        return get_translated(obj, 'degree', self.context.get('lang', 'uz'))

    def get_title_translated(self, obj):
        return get_translated(obj, 'title', self.context.get('lang', 'uz'))

    def get_awards_translated(self, obj):
        return get_translated(obj, 'awards', self.context.get('lang', 'uz'))

    def get_biography_translated(self, obj):
        return get_translated(obj, 'biography', self.context.get('lang', 'uz'))


class PersonnelSerializer(serializers.ModelSerializer):
    """Serializer for Personnel model."""
    category_display = serializers.CharField(
        source='get_category_display',
        read_only=True
    )
    photo_url = serializers.SerializerMethodField()
    position_translated = serializers.SerializerMethodField()
    duties_translated = serializers.SerializerMethodField()
    biography_translated = serializers.SerializerMethodField()

    class Meta:
        model = Personnel
        fields = [
            'id', 'full_name',
            'position', 'position_ru', 'position_en', 'position_translated',
            'phone', 'email', 'reception_hours',
            'photo', 'photo_url', 'category', 'category_display',
            'duties', 'duties_ru', 'duties_en', 'duties_translated',
            'biography', 'biography_ru', 'biography_en', 'biography_translated',
            'order', 'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_photo_url(self, obj):
        request = self.context.get('request')
        if obj.photo:
            if request:
                return request.build_absolute_uri(obj.photo.url)
            return obj.photo.url
        return None

    def get_position_translated(self, obj):
        return get_translated(obj, 'position', self.context.get('lang', 'uz'))

    def get_duties_translated(self, obj):
        return get_translated(obj, 'duties', self.context.get('lang', 'uz'))

    def get_biography_translated(self, obj):
        return get_translated(obj, 'biography', self.context.get('lang', 'uz'))


class CourseSerializer(serializers.ModelSerializer):
    """Serializer for Course model."""
    course_type_display = serializers.CharField(
        source='get_course_type_display',
        read_only=True
    )
    photo_url = serializers.SerializerMethodField()
    title_translated = serializers.SerializerMethodField()
    description_translated = serializers.SerializerMethodField()

    class Meta:
        model = Course
        fields = [
            'id',
            'title', 'title_ru', 'title_en', 'title_translated',
            'course_type', 'course_type_display',
            'duration',
            'description', 'description_ru', 'description_en', 'description_translated',
            'phone_numbers', 'email',
            'telegram_link', 'photo', 'photo_url', 'is_active', 'order',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_photo_url(self, obj):
        request = self.context.get('request')
        if obj.photo:
            if request:
                return request.build_absolute_uri(obj.photo.url)
            return obj.photo.url
        return None

    def get_title_translated(self, obj):
        return get_translated(obj, 'title', self.context.get('lang', 'uz'))

    def get_description_translated(self, obj):
        return get_translated(obj, 'description', self.context.get('lang', 'uz'))


class JournalIssueSerializer(serializers.ModelSerializer):
    """Serializer for JournalIssue model - simplified."""
    pdf_url = serializers.SerializerMethodField()
    thumbnail_url = serializers.SerializerMethodField()

    class Meta:
        model = JournalIssue
        fields = [
            'id', 'year', 'issue_number',
            'pdf_file', 'pdf_url', 'thumbnail', 'thumbnail_url',
            'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_pdf_url(self, obj):
        request = self.context.get('request')
        if obj.pdf_file:
            if request:
                return request.build_absolute_uri(obj.pdf_file.url)
            return obj.pdf_file.url
        return None

    def get_thumbnail_url(self, obj):
        request = self.context.get('request')
        if obj.thumbnail:
            if request:
                return request.build_absolute_uri(obj.thumbnail.url)
            return obj.thumbnail.url
        return None


class DocumentSerializer(serializers.ModelSerializer):
    """Serializer for Document model - simplified."""
    category_display = serializers.CharField(
        source='get_category_display',
        read_only=True
    )
    file_url = serializers.SerializerMethodField()
    cover_image_url = serializers.SerializerMethodField()
    title_translated = serializers.SerializerMethodField()

    class Meta:
        model = Document
        fields = [
            'id', 'title', 'title_ru', 'title_en', 'title_translated',
            'category', 'category_display',
            'file', 'file_url', 'cover_image', 'cover_image_url',
            'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_file_url(self, obj):
        request = self.context.get('request')
        if obj.file:
            if request:
                return request.build_absolute_uri(obj.file.url)
            return obj.file.url
        return None

    def get_cover_image_url(self, obj):
        request = self.context.get('request')
        if obj.cover_image:
            if request:
                return request.build_absolute_uri(obj.cover_image.url)
            return obj.cover_image.url
        return None

    def get_title_translated(self, obj):
        return get_translated(obj, 'title', self.context.get('lang', 'uz'))


class ArtGalleryItemSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()
    title_translated = serializers.SerializerMethodField()
    description_translated = serializers.SerializerMethodField()

    class Meta:
        model = ArtGalleryItem
        fields = [
            'id', 'title', 'title_ru', 'title_en', 'title_translated',
            'author', 'image', 'image_url',
            'description', 'description_ru', 'description_en', 'description_translated',
            'order', 'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_image_url(self, obj):
        request = self.context.get('request')
        if obj.image:
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return None

    def get_title_translated(self, obj):
        return get_translated(obj, 'title', self.context.get('lang', 'uz'))

    def get_description_translated(self, obj):
        return get_translated(obj, 'description', self.context.get('lang', 'uz'))


class AppealSerializer(serializers.ModelSerializer):
    appeal_type_display = serializers.CharField(source='get_appeal_type_display', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)

    class Meta:
        model = Appeal
        fields = [
            'id', 'full_name', 'appeal_type', 'appeal_type_display',
            'description', 'phone', 'email', 'telegram_link',
            'status', 'status_display', 'admin_note',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'status', 'admin_note', 'created_at', 'updated_at']


class ApplicationSerializer(serializers.ModelSerializer):
    application_type_display = serializers.CharField(source='get_application_type_display', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    decision_type_display = serializers.CharField(source='get_decision_type_display', read_only=True)
    application_number_display = serializers.SerializerMethodField()
    diploma_file_url = serializers.SerializerMethodField()
    diploma_supplement_file_url = serializers.SerializerMethodField()
    portfolio_file_url = serializers.SerializerMethodField()

    class Meta:
        model = Application
        fields = [
            'id', 'application_number', 'application_number_display',
            'full_name', 'application_type', 'application_type_display',
            'workplace', 'direction', 'diploma_specialty',
            'diploma_file', 'diploma_file_url',
            'diploma_supplement_file', 'diploma_supplement_file_url',
            'portfolio_file', 'portfolio_file_url',
            'phone', 'telegram_link',
            'status', 'status_display',
            'decision_type', 'decision_type_display',
            'score_subjects', 'score_competencies', 'score_creative',
            'score_qualification', 'score_credits', 'score_experience',
            'score_portfolio', 'total_score',
            'admin_note',
            'created_at', 'updated_at'
        ]
        read_only_fields = [
            'id', 'application_number', 'application_number_display',
            'diploma_file_url', 'diploma_supplement_file_url', 'portfolio_file_url',
            'status', 'decision_type',
            'score_subjects', 'score_competencies', 'score_creative',
            'score_qualification', 'score_credits', 'score_experience',
            'score_portfolio', 'total_score',
            'admin_note', 'created_at', 'updated_at'
        ]

    ALLOWED_EXTENSIONS = {'pdf', 'jpg', 'jpeg', 'png', 'webp', 'heic', 'heif', 'doc', 'docx', 'zip', 'rar'}
    MAX_FILE_SIZE = 25 * 1024 * 1024  # 25 MB

    def _validate_uploaded_file(self, file_obj, field_name):
        if not file_obj:
            return file_obj
        if hasattr(file_obj, 'size') and file_obj.size > self.MAX_FILE_SIZE:
            raise serializers.ValidationError(f"{field_name} hajmi 25 MB dan oshmasligi kerak.")
        name = getattr(file_obj, 'name', '')
        if '.' in name:
            ext = name.rsplit('.', 1)[-1].lower()
            if ext not in self.ALLOWED_EXTENSIONS:
                allowed_str = ', '.join(sorted(self.ALLOWED_EXTENSIONS))
                raise serializers.ValidationError(
                    f"{field_name} uchun ruxsat etilmagan format (.{ext}). Faqat ruxsat etilgan formatlar: {allowed_str}"
                )
        return file_obj

    def validate_diploma_file(self, value):
        return self._validate_uploaded_file(value, "Diplom fayli")

    def validate_diploma_supplement_file(self, value):
        return self._validate_uploaded_file(value, "Diplom ilovasi fayli")

    def validate_portfolio_file(self, value):
        return self._validate_uploaded_file(value, "Portfolio fayli")

    def _file_url(self, file_field):
        if not file_field:
            return None
        request = self.context.get('request')
        if request:
            return request.build_absolute_uri(file_field.url)
        return file_field.url

    def get_diploma_file_url(self, obj):
        return self._file_url(obj.diploma_file)

    def get_diploma_supplement_file_url(self, obj):
        return self._file_url(obj.diploma_supplement_file)

    def get_portfolio_file_url(self, obj):
        return self._file_url(obj.portfolio_file)

    def get_application_number_display(self, obj):
        if obj.application_number:
            return obj.application_number
        prefix = 'QT' if obj.application_type == 'retraining' else 'MO'
        year = obj.created_at.year if obj.created_at else 2026
        return f"{prefix}-{year}-{obj.pk:04d}"


class ApplicationTrackSerializer(serializers.ModelSerializer):
    """Explicit allowlist: never expose documents, contact details or internal notes."""
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    application_type_display = serializers.CharField(source='get_application_type_display', read_only=True)
    class Meta:
        model = Application
        fields = ['id', 'application_number', 'application_type', 'application_type_display',
                  'status', 'status_display', 'created_at']
        read_only_fields = fields


class YearlyStatisticsSerializer(serializers.ModelSerializer):
    """Serializer for YearlyStatistics model."""

    class Meta:
        model = YearlyStatistics
        fields = [
            'id', 'year', 'professional_development_count',
            'retraining_count', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class StatisticsSerializer(serializers.ModelSerializer):
    """Serializer for Statistics model."""
    yearly_data = serializers.SerializerMethodField()
    report_details = serializers.SerializerMethodField()

    class Meta:
        model = Statistics
        fields = [
            'id', 'total_pedagogs', 'professors', 'dotsents', 'academics', 'potential',
            'yearly_data', 'report_details', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_yearly_data(self, obj):
        from django.db.models import Count

        yearly_stats = YearlyStatistics.objects.all()
        rows = YearlyStatisticsSerializer(yearly_stats, many=True).data
        by_year = {str(r['year']): r for r in rows}

        completed_by_year = (
            TrainingPlanRecord.objects
            .filter(is_active=True, attendance_status='completed', plan_year__isnull=False)
            .values('plan_year')
            .annotate(cnt=Count('id'))
        )
        for item in completed_by_year:
            yr = str(item['plan_year'])
            cnt = int(item['cnt'] or 0)
            if cnt <= 0:
                continue
            if yr in by_year:
                by_year[yr]['professional_development_count'] = int(by_year[yr].get('professional_development_count') or 0) + cnt
            else:
                new_row = {
                    'id': None,
                    'year': yr,
                    'professional_development_count': cnt,
                    'retraining_count': 0,
                    'created_at': None,
                    'updated_at': None,
                }
                rows.append(new_row)
                by_year[yr] = new_row

        rows.sort(key=lambda r: str(r.get('year') or ''), reverse=True)
        return rows

    def get_report_details(self, obj):
        from .stats_report import get_stats_report
        report = dict(get_stats_report())
        completed_mo_count = TrainingPlanRecord.objects.filter(
            is_active=True,
            attendance_status='completed',
        ).count()
        report['completed_mo_count'] = completed_mo_count
        report['mo_total'] = int(report.get('mo_total') or 0) + completed_mo_count
        return report


class AllDataSerializer(serializers.Serializer):
    """Serializer for returning all data at once (for initial load)."""
    news = NewsSerializer(many=True, read_only=True)
    gallery = GalleryItemSerializer(many=True, read_only=True)
    listeners = ListenerSerializer(many=True, read_only=True)
    teachers = TeacherSerializer(many=True, read_only=True)
    personnel = PersonnelSerializer(many=True, read_only=True)
    courses = CourseSerializer(many=True, read_only=True)
    journal_issues = JournalIssueSerializer(many=True, read_only=True)
    documents = DocumentSerializer(many=True, read_only=True)
    statistics = StatisticsSerializer(read_only=True)


class AppHeroImageSerializer(serializers.ModelSerializer):
    """Serializer for AppHeroImage model."""
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = AppHeroImage
        fields = ['id', 'image', 'image_url', 'order']
        read_only_fields = ['id']

    def get_image_url(self, obj):
        request = self.context.get('request')
        if obj.image:
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return None


class AppContentSerializer(serializers.ModelSerializer):
    """Serializer for AppContent singleton model."""
    structure_image_url = serializers.SerializerMethodField()
    header_logo_url = serializers.SerializerMethodField()
    footer_logo_url = serializers.SerializerMethodField()
    hero_images = serializers.SerializerMethodField()
    history_translated = serializers.SerializerMethodField()
    structure_translated = serializers.SerializerMethodField()
    student_notes_translated = serializers.SerializerMethodField()
    site_name_translated = serializers.SerializerMethodField()

    class Meta:
        model = AppContent
        fields = [
            'id',
            'history', 'history_ru', 'history_en', 'history_translated',
            'structure', 'structure_ru', 'structure_en', 'structure_translated',
            'structure_image', 'structure_image_url',
            'student_notes', 'student_notes_ru', 'student_notes_en', 'student_notes_translated',
            'contact_info', 'address', 'map_embed_url',
            'site_name', 'site_name_ru', 'site_name_en', 'site_name_translated',
            'header_logo', 'header_logo_url',
            'footer_logo', 'footer_logo_url', 'hero_video_url', 'hero_images',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_structure_image_url(self, obj):
        request = self.context.get('request')
        if obj.structure_image:
            if request:
                return request.build_absolute_uri(obj.structure_image.url)
            return obj.structure_image.url
        return None

    def get_header_logo_url(self, obj):
        request = self.context.get('request')
        if obj.header_logo:
            if request:
                return request.build_absolute_uri(obj.header_logo.url)
            return obj.header_logo.url
        return None

    def get_footer_logo_url(self, obj):
        request = self.context.get('request')
        if obj.footer_logo:
            if request:
                return request.build_absolute_uri(obj.footer_logo.url)
            return obj.footer_logo.url
        return None

    def get_hero_images(self, obj):
        request = self.context.get('request')
        items = []
        for image in obj.hero_images.all().order_by('order', '-created_at'):
            image_url = request.build_absolute_uri(image.image.url) if request and image.image else (image.image.url if image.image else None)
            items.append({
                'id': image.id,
                'image_url': image_url,
                'order': image.order,
            })
        return items

    def get_history_translated(self, obj):
        return get_translated(obj, 'history', self.context.get('lang', 'uz'))

    def get_structure_translated(self, obj):
        return get_translated(obj, 'structure', self.context.get('lang', 'uz'))

    def get_student_notes_translated(self, obj):
        return get_translated(obj, 'student_notes', self.context.get('lang', 'uz'))

    def get_site_name_translated(self, obj):
        return get_translated(obj, 'site_name', self.context.get('lang', 'uz'))


class JournalSettingsSerializer(serializers.ModelSerializer):
    """Serializer for JournalSettings singleton model."""
    article_rules_pdf_url = serializers.SerializerMethodField()
    article_rules_text_translated = serializers.SerializerMethodField()
    about_journal_translated = serializers.SerializerMethodField()

    class Meta:
        model = JournalSettings
        fields = [
            'id',
            'article_rules_text', 'article_rules_text_ru', 'article_rules_text_en', 'article_rules_text_translated',
            'article_rules_pdf', 'article_rules_pdf_url',
            'about_journal', 'about_journal_ru', 'about_journal_en', 'about_journal_translated',
            'phone', 'editorial_address', 'email',
            'telegram_primary', 'telegram_secondary', 'instagram', 'facebook',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_article_rules_pdf_url(self, obj):
        request = self.context.get('request')
        if obj.article_rules_pdf:
            if request:
                return request.build_absolute_uri(obj.article_rules_pdf.url)
            return obj.article_rules_pdf.url
        return None

    def get_article_rules_text_translated(self, obj):
        return get_translated(obj, 'article_rules_text', self.context.get('lang', 'uz'))

    def get_about_journal_translated(self, obj):
        return get_translated(obj, 'about_journal', self.context.get('lang', 'uz'))


class InternationalSettingsSerializer(serializers.ModelSerializer):
    class Meta:
        model = InternationalSettings
        fields = [
            'id', 'hero_title', 'hero_description', 'about_text',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class InternationalPartnerSerializer(serializers.ModelSerializer):
    photo_url = serializers.SerializerMethodField()

    class Meta:
        model = InternationalPartner
        fields = [
            'id', 'name', 'country', 'description',
            'photo', 'photo_url', 'order', 'is_active',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_photo_url(self, obj):
        request = self.context.get('request')
        if obj.photo:
            if request:
                return request.build_absolute_uri(obj.photo.url)
            return obj.photo.url
        return None


class InternationalProjectImageSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = InternationalProjectImage
        fields = ['id', 'image', 'image_url', 'order']
        read_only_fields = ['id']

    def get_image_url(self, obj):
        request = self.context.get('request')
        if obj.image:
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return None


class InternationalProjectSerializer(serializers.ModelSerializer):
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    partners = serializers.SerializerMethodField()
    images = InternationalProjectImageSerializer(many=True, read_only=True)
    title_translated = serializers.SerializerMethodField()
    description_translated = serializers.SerializerMethodField()

    class Meta:
        model = InternationalProject
        fields = [
            'id',
            'title', 'title_ru', 'title_en', 'title_translated',
            'description', 'description_ru', 'description_en', 'description_translated',
            'partners_text', 'partners',
            'start_date', 'end_date', 'status', 'status_display',
            'images', 'order', 'is_active', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_partners(self, obj):
        return [item.strip() for item in obj.partners_text.split(',') if item.strip()]

    def get_title_translated(self, obj):
        return get_translated(obj, 'title', self.context.get('lang', 'uz'))

    def get_description_translated(self, obj):
        return get_translated(obj, 'description', self.context.get('lang', 'uz'))


class InternationalMediaSerializer(serializers.ModelSerializer):
    media_type_display = serializers.CharField(source='get_media_type_display', read_only=True)
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = InternationalMedia
        fields = [
            'id', 'title', 'description', 'media_type', 'media_type_display',
            'image', 'image_url', 'youtube_url', 'order', 'is_active',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_image_url(self, obj):
        request = self.context.get('request')
        if obj.image:
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return None

from .models import Department, DepartmentTask, DepartmentPost, DepartmentPostImage, DepartmentImage, DepartmentVideo, Pedagogue, PedagogueProject, PedagogueProjectImage, AntiCorruptionContent, AntiCorruptionDocument, AntiCorruptionPost, AntiCorruptionPostImage

class DepartmentTaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = DepartmentTask
        fields = '__all__'

class DepartmentImageSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = DepartmentImage
        fields = ['id', 'image', 'image_url', 'order']

    def get_image_url(self, obj):
        request = self.context.get('request')
        if obj.image:
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return None

class DepartmentVideoSerializer(serializers.ModelSerializer):
    class Meta:
        model = DepartmentVideo
        fields = '__all__'




class DepartmentPostImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = DepartmentPostImage
        fields = '__all__'

class DepartmentPostSerializer(serializers.ModelSerializer):
    images = DepartmentPostImageSerializer(many=True, read_only=True)
    
    class Meta:
        model = DepartmentPost
        fields = '__all__'

class DepartmentSerializer(serializers.ModelSerializer):
    department_tasks = DepartmentTaskSerializer(many=True, read_only=True)
    department_posts = serializers.SerializerMethodField()
    images = DepartmentImageSerializer(many=True, read_only=True)
    videos = DepartmentVideoSerializer(many=True, read_only=True)

    class Meta:
        model = Department
        fields = '__all__'

    def get_department_posts(self, obj):
        posts = obj.posts.filter(is_active=True)
        return DepartmentPostSerializer(posts, many=True, context=self.context).data

class PedagogueProjectImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PedagogueProjectImage
        fields = '__all__'

class PedagogueProjectSerializer(serializers.ModelSerializer):
    images = PedagogueProjectImageSerializer(many=True, read_only=True)
    pedagogue_name = serializers.SerializerMethodField()

    class Meta:
        model = PedagogueProject
        fields = '__all__'

    def get_pedagogue_name(self, obj):
        if obj.pedagogue:
            return obj.pedagogue.full_name or ''
        return ''

class PedagogueSerializer(serializers.ModelSerializer):
    projects = PedagogueProjectSerializer(many=True, read_only=True)
    
    class Meta:
        model = Pedagogue
        fields = '__all__'


class AntiCorruptionDocumentSerializer(serializers.ModelSerializer):
    file_url = serializers.SerializerMethodField()

    class Meta:
        model = AntiCorruptionDocument
        fields = '__all__'

    def get_file_url(self, obj):
        if obj.file:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.file.url)
            return obj.file.url
        return ''


class AntiCorruptionContentSerializer(serializers.ModelSerializer):
    officer_photo_url = serializers.SerializerMethodField()

    class Meta:
        model = AntiCorruptionContent
        fields = '__all__'

    def get_officer_photo_url(self, obj):
        if obj.officer_photo:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.officer_photo.url)
            return obj.officer_photo.url
        return ''


class AntiCorruptionPostImageSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = AntiCorruptionPostImage
        fields = ['id', 'image', 'image_url', 'order']

    def get_image_url(self, obj):
        if obj.image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return ''


class AntiCorruptionPostSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()
    images = AntiCorruptionPostImageSerializer(many=True, read_only=True)

    class Meta:
        model = AntiCorruptionPost
        fields = '__all__'

    def get_image_url(self, obj):
        if obj.image:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.image.url)
            return obj.image.url
        return ''


from .models import Survey, SurveyQuestion, SurveyResponse, SurveyAnswer


class SurveyQuestionSerializer(serializers.ModelSerializer):
    question_text_translated = serializers.SerializerMethodField()
    options_translated = serializers.SerializerMethodField()
    detail_label_translated = serializers.SerializerMethodField()
    detail_trigger_translated = serializers.SerializerMethodField()

    class Meta:
        model = SurveyQuestion
        fields = [
            'id', 'order', 'question_type', 'is_required',
            'question_text', 'question_text_ru', 'question_text_en', 'question_text_translated',
            'options_json', 'options_ru_json', 'options_en_json', 'options_translated',
            'has_detail_input', 'detail_trigger', 'detail_trigger_translated',
            'detail_label', 'detail_label_ru', 'detail_label_en', 'detail_label_translated',
        ]

    def get_question_text_translated(self, obj):
        return get_translated(obj, 'question_text', self.context.get('lang', 'uz'))

    def get_options_translated(self, obj):
        lang = self.context.get('lang', 'uz')
        base_opts = list(obj.options_json or [])
        if lang == 'ru' and obj.options_ru_json and len(obj.options_ru_json) == len(base_opts):
            return obj.options_ru_json
        if lang == 'en' and obj.options_en_json and len(obj.options_en_json) == len(base_opts):
            return obj.options_en_json
        if lang in ('ru', 'en') and base_opts:
            return [auto_translate(str(o), lang) for o in base_opts]
        return base_opts

    def get_detail_label_translated(self, obj):
        return get_translated(obj, 'detail_label', self.context.get('lang', 'uz'))

    def get_detail_trigger_translated(self, obj):
        if not obj.detail_trigger:
            return ''
        base_opts = list(obj.options_json or [])
        tr_opts = self.get_options_translated(obj)
        if obj.detail_trigger in base_opts:
            idx = base_opts.index(obj.detail_trigger)
            if idx < len(tr_opts):
                return tr_opts[idx]
        return obj.detail_trigger


class SurveySerializer(serializers.ModelSerializer):
    title_translated = serializers.SerializerMethodField()
    description_translated = serializers.SerializerMethodField()
    thanks_message_translated = serializers.SerializerMethodField()
    questions = SurveyQuestionSerializer(many=True, read_only=True)
    questions_count = serializers.SerializerMethodField()

    class Meta:
        model = Survey
        fields = [
            'id', 'title', 'title_ru', 'title_en', 'title_translated',
            'description', 'description_ru', 'description_en', 'description_translated',
            'thanks_message', 'thanks_message_ru', 'thanks_message_en', 'thanks_message_translated',
            'is_anonymous', 'allow_multiple', 'status',
            'start_date', 'end_date', 'order', 'is_active',
            'questions_count', 'questions', 'created_at',
        ]

    def get_title_translated(self, obj):
        return get_translated(obj, 'title', self.context.get('lang', 'uz'))

    def get_description_translated(self, obj):
        return get_translated(obj, 'description', self.context.get('lang', 'uz'))

    def get_thanks_message_translated(self, obj):
        return get_translated(obj, 'thanks_message', self.context.get('lang', 'uz'))

    def get_questions_count(self, obj):
        return obj.questions.count()

