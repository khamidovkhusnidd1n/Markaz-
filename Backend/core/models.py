"""
Models for the Educational Center Management System.
Simplified and cleaned up version.
"""
import os
import uuid
from django.db import models
from django.utils import timezone
from django.core.validators import MinValueValidator, MaxValueValidator, FileExtensionValidator
from core.validators import validate_safe_upload
from core.storage import PrivateApplicationStorage
from .training_plan_utils import (
    MONTH_CHOICES,
    MONTH_LABEL_MAP,
    clean_person_name,
    clean_workplace_text,
    normalize_direction,
    normalize_region,
    parse_year_and_month,
)
from .uzbek_alphabet import to_new_uzbek_alphabet


def generate_unique_filename(instance, filename):
    """Generate unique filename for uploaded files with sanitized extension."""
    import re
    ext = filename.split('.')[-1].lower() if '.' in filename else 'bin'
    ext = re.sub(r'[^a-z0-9]', '', ext)[:10] or 'bin'
    unique_name = f"{uuid.uuid4().hex}.{ext}"
    model_name = instance.__class__.__name__.lower()
    return os.path.join(f'uploads/{model_name}/', unique_name)


class BaseModel(models.Model):
    """Abstract base model with common fields."""
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="O'zgartirilgan vaqt")

    class Meta:
        abstract = True


class News(BaseModel):
    """Yangiliklar modeli"""
    title = models.CharField(max_length=500, verbose_name="Sarlavha")
    title_ru = models.CharField(max_length=500, blank=True, default='', verbose_name="Sarlavha (RU)")
    title_en = models.CharField(max_length=500, blank=True, default='', verbose_name="Sarlavha (EN)")
    category = models.ForeignKey(
        'NewsCategory',
        on_delete=models.SET_NULL,
        related_name='news_items',
        blank=True,
        null=True,
        verbose_name="Kategoriya"
    )
    content = models.TextField(verbose_name="Matn")
    content_ru = models.TextField(blank=True, default='', verbose_name="Matn (RU)")
    content_en = models.TextField(blank=True, default='', verbose_name="Matn (EN)")
    is_important = models.BooleanField(default=False, verbose_name="Muhim")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    views_count = models.PositiveIntegerField(default=0, verbose_name="Ko'rishlar soni")

    class Meta:
        verbose_name = "Yangilik"
        verbose_name_plural = "Yangiliklar"
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if not self.title_ru or not self.title_en or not self.content_ru or not self.content_en:
            try:
                import urllib.request
                import urllib.parse
                import json
                import re

                def strip_html(text):
                    if not text: return ""
                    return re.sub(r'<[^>]+>', ' ', text).strip()

                def translate_text(text, target):
                    plain = strip_html(text)
                    if not plain:
                        return ''
                    try:
                        url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=uz&tl={target}&dt=t&q=" + urllib.parse.quote(plain)
                        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                        res = urllib.request.urlopen(req, timeout=5)
                        data = json.loads(res.read())
                        return "".join([d[0] for d in data[0] if d[0]])
                    except Exception as e:
                        print("Direct translation error:", e)
                        return ''

                fields = []
                for f in fields:
                    val = getattr(self, f, '')
                    if val:
                        if not getattr(self, f'{f}_ru', ''):
                            setattr(self, f'{f}_ru', translate_text(val, 'ru') or '')
                        if not getattr(self, f'{f}_en', ''):
                            setattr(self, f'{f}_en', translate_text(val, 'en') or '')
            except Exception as e:
                print(f"News translation failed: {e}")
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class NewsImage(BaseModel):
    """Yangilik rasmlari (inline)"""
    news = models.ForeignKey(News, on_delete=models.CASCADE, related_name='images', verbose_name="Yangilik")
    image = models.ImageField(upload_to=generate_unique_filename, verbose_name="Rasm")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")

    class Meta:
        verbose_name = "Rasm"
        verbose_name_plural = "Rasmlar"
        ordering = ['order']

    def save(self, *args, **kwargs):
        if self.image:
            try:
                from .image_utils import compress_image
                from django.core.files.uploadedfile import UploadedFile
                if hasattr(self.image, 'file') and isinstance(self.image.file, UploadedFile):
                    self.image = compress_image(self.image)
            except Exception:
                pass
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Rasm #{self.order} - {self.news.title[:30]}"


class NewsCategory(BaseModel):
    """Yangilik kategoriyalari."""
    name = models.CharField(max_length=150, unique=True, verbose_name="Kategoriya nomi")
    name_ru = models.CharField(max_length=150, blank=True, default='', verbose_name="Kategoriya nomi (RU)")
    name_en = models.CharField(max_length=150, blank=True, default='', verbose_name="Kategoriya nomi (EN)")
    slug = models.SlugField(max_length=180, unique=True, verbose_name="Slug")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")
    is_active = models.BooleanField(default=True, verbose_name="Faol")

    class Meta:
        verbose_name = "Yangilik kategoriyasi"
        verbose_name_plural = "Yangilik kategoriyalari"
        ordering = ['order', 'name']

    def save(self, *args, **kwargs):
        if not self.name_ru or not self.name_en:
            try:
                import urllib.request
                import urllib.parse
                import json
                import re

                def strip_html(text):
                    if not text: return ""
                    return re.sub(r'<[^>]+>', ' ', text).strip()

                def translate_text(text, target):
                    plain = strip_html(text)
                    if not plain:
                        return ''
                    try:
                        url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=uz&tl={target}&dt=t&q=" + urllib.parse.quote(plain)
                        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                        res = urllib.request.urlopen(req, timeout=5)
                        data = json.loads(res.read())
                        return "".join([d[0] for d in data[0] if d[0]])
                    except Exception as e:
                        print("Direct translation error:", e)
                        return ''

                fields = []
                for f in fields:
                    val = getattr(self, f, '')
                    if val:
                        if not getattr(self, f'{f}_ru', ''):
                            setattr(self, f'{f}_ru', translate_text(val, 'ru') or '')
                        if not getattr(self, f'{f}_en', ''):
                            setattr(self, f'{f}_en', translate_text(val, 'en') or '')
            except Exception as e:
                print(f"NewsCategory translation failed: {e}")
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class GalleryItem(BaseModel):
    """Galereya modeli (albom - bir nechta rasm bilan)"""
    title = models.CharField(max_length=200, verbose_name="Sarlavha", blank=True, default="")
    cover_image = models.ImageField(upload_to=generate_unique_filename, verbose_name="Muqova rasmi")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")
    is_active = models.BooleanField(default=True, verbose_name="Faol")

    class Meta:
        verbose_name = "Galereya albomi"
        verbose_name_plural = "Galereya"
        ordering = ['order', '-created_at']

    def save(self, *args, **kwargs):
        if self.cover_image:
            try:
                from .image_utils import compress_image
                from django.core.files.uploadedfile import UploadedFile
                if hasattr(self.cover_image, 'file') and isinstance(self.cover_image.file, UploadedFile):
                    self.cover_image = compress_image(self.cover_image)
            except Exception:
                pass
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title or f"Albom #{self.pk}"


class GalleryImage(BaseModel):
    """Galereya ichidagi rasmlar"""
    gallery = models.ForeignKey(GalleryItem, on_delete=models.CASCADE, related_name='images', verbose_name="Galereya")
    image = models.ImageField(upload_to=generate_unique_filename, verbose_name="Rasm")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")

    class Meta:
        verbose_name = "Galereya rasmi"
        verbose_name_plural = "Galereya rasmlari"
        ordering = ['order', '-created_at']

    def save(self, *args, **kwargs):
        if self.image:
            try:
                from .image_utils import compress_image
                from django.core.files.uploadedfile import UploadedFile
                if hasattr(self.image, 'file') and isinstance(self.image.file, UploadedFile):
                    self.image = compress_image(self.image)
            except Exception:
                pass
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Rasm #{self.order} - {self.gallery}"


class ArtGalleryItem(BaseModel):
    """Art galereya asarlari."""
    title = models.CharField(max_length=250, verbose_name="Asar nomi")
    title_ru = models.CharField(max_length=250, blank=True, default='', verbose_name="Asar nomi (RU)")
    title_en = models.CharField(max_length=250, blank=True, default='', verbose_name="Asar nomi (EN)")
    author = models.CharField(max_length=250, verbose_name="Muallif")
    image = models.ImageField(upload_to=generate_unique_filename, verbose_name="Foto")
    description = models.TextField(blank=True, verbose_name="Tavsif")
    description_ru = models.TextField(blank=True, default='', verbose_name="Tavsif (RU)")
    description_en = models.TextField(blank=True, default='', verbose_name="Tavsif (EN)")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")
    is_active = models.BooleanField(default=True, verbose_name="Faol")

    class Meta:
        verbose_name = "Art galereya asari"
        verbose_name_plural = "Art galereya"
        ordering = ['order', '-created_at']

    def save(self, *args, **kwargs):
        if not getattr(self, 'title_ru', '') or not getattr(self, 'title_en', '') or not getattr(self, 'description_ru', '') or not getattr(self, 'description_en', ''):
            try:
                import urllib.request
                import urllib.parse
                import json
                import re

                def strip_html(text):
                    if not text: return ""
                    return re.sub(r'<[^>]+>', ' ', text).strip()

                def translate_text(text, target):
                    plain = strip_html(text)
                    if not plain:
                        return ''
                    try:
                        url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=uz&tl={target}&dt=t&q=" + urllib.parse.quote(plain)
                        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                        res = urllib.request.urlopen(req, timeout=5)
                        data = json.loads(res.read())
                        return "".join([d[0] for d in data[0] if d[0]])
                    except Exception as e:
                        print("Direct translation error:", e)
                        return ''

                fields = []
                for f in fields:
                    val = getattr(self, f, '')
                    if val:
                        if not getattr(self, f'{f}_ru', ''):
                            setattr(self, f'{f}_ru', translate_text(val, 'ru') or '')
                        if not getattr(self, f'{f}_en', ''):
                            setattr(self, f'{f}_en', translate_text(val, 'en') or '')
            except Exception as e:
                print(f"ArtGalleryItem translation failed: {e}")
        super().save(*args, **kwargs)


    def __str__(self):
        return f"{self.title} - {self.author}"


class Appeal(BaseModel):
    """Virtual qabulxona murojaatlari."""
    TYPE_CHOICES = [
        ('murojaat', 'Murojaat'),
        ('shikoyat', 'Shikoyat'),
        ('taklif', 'Taklif'),
    ]
    STATUS_CHOICES = [
        ('pending', 'Kutilmoqda'),
        ('in_progress', 'Jarayonda'),
        ('resolved', 'Ko\'rib chiqildi'),
        ('rejected', 'Rad etildi'),
    ]

    full_name = models.CharField(max_length=300, verbose_name="Murojaatchi F.I.SH")
    appeal_type = models.CharField(max_length=20, choices=TYPE_CHOICES, verbose_name="Murojaat turi")
    description = models.TextField(verbose_name="Tavsif")
    phone = models.CharField(max_length=50, verbose_name="Telefon raqami")
    email = models.EmailField(blank=True, verbose_name="Elektron pochta")
    telegram_link = models.URLField(blank=True, verbose_name="Telegram link")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name="Holati")
    admin_note = models.TextField(blank=True, verbose_name="Admin izohi / Rezolyutsiya")

    class Meta:
        verbose_name = "Murojaat"
        verbose_name_plural = "Murojaatlar"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.full_name} - {self.appeal_type}"


class Application(BaseModel):
    """Ariza yuborish yozuvlari (I-116-sonli buyruq bo'yicha baholash va progress bilan)."""
    TYPE_CHOICES = [
        ('professional_development', 'Malaka oshirish'),
        ('retraining', 'Qayta tayyorlash'),
    ]
    STATUS_CHOICES = [
        ('pending', '1-bosqich: Hujjatlar qabul qilindi (Kutilmoqda)'),
        ('in_progress', '2-bosqich: Dastlabki tekshiruv (Muvofiqlik jadvali bo\'yicha)'),
        ('commission_review', '3-bosqich: Ekspert komissiyasi baholashida (100 ballik tizim)'),
        ('creative_exam', '3.1-bosqich: Qo\'shimcha suhbat / Ijodiy sinov jarayonida'),
        ('resolved', '4-bosqich: Qabul qilindi (Mos / Turdosh)'),
        ('conditional_accepted', '4-bosqich: Shartli qabul qilindi (Qisman turdosh)'),
        ('rejected', '4-bosqich: Rad etildi (Mos emas)'),
        ('appeal', 'Apellyatsiya ko\'rib chiqilmoqda'),
    ]
    DECISION_CHOICES = [
        ('pending', 'Ko\'rib chiqilmoqda'),
        ('direct_match', 'To\'g\'ridan-to\'g\'ri mos (Komissiyasiz qabul)'),
        ('compatible', 'Mos / Turdosh (80–100 ball) — Qabul qilindi'),
        ('conditional', 'Shartli mos / Qisman turdosh (60–79 ball) — Suhbat/ijodiy sinov sharti bilan'),
        ('incompatible', 'Mos emas (0–59 ball) — Rad etildi'),
    ]

    application_number = models.CharField(
        max_length=30,
        blank=True,
        default='',
        db_index=True,
        verbose_name="Ariza raqami"
    )
    full_name = models.CharField(max_length=300, verbose_name="F.I.SH")
    application_type = models.CharField(max_length=40, choices=TYPE_CHOICES, verbose_name="Ariza turi")
    workplace = models.CharField(max_length=500, verbose_name="Asosiy ish joyi")
    direction = models.CharField(max_length=300, verbose_name="Yo'nalish")
    diploma_specialty = models.CharField(
        max_length=400,
        blank=True,
        default='',
        verbose_name="Diplom bo'yicha ma'lumoti va mutaxassisligi"
    )
    APPLICATION_FILE_EXTENSIONS = ['pdf', 'jpg', 'jpeg', 'png', 'webp', 'heic', 'heif', 'doc', 'docx', 'zip', 'rar']

    diploma_file = models.FileField(
        upload_to=generate_unique_filename,
        storage=PrivateApplicationStorage(),
        blank=True,
        null=True,
        validators=[FileExtensionValidator(allowed_extensions=APPLICATION_FILE_EXTENSIONS), validate_safe_upload],
        verbose_name="Diplom nusxasi (PDF / Rasm)"
    )
    diploma_supplement_file = models.FileField(
        upload_to=generate_unique_filename,
        storage=PrivateApplicationStorage(),
        blank=True,
        null=True,
        validators=[FileExtensionValidator(allowed_extensions=APPLICATION_FILE_EXTENSIONS), validate_safe_upload],
        verbose_name="Diplom ilovasi — fanlar va soatlar (PDF / Rasm)"
    )
    portfolio_file = models.FileField(
        upload_to=generate_unique_filename,
        storage=PrivateApplicationStorage(),
        blank=True,
        null=True,
        validators=[FileExtensionValidator(allowed_extensions=APPLICATION_FILE_EXTENSIONS), validate_safe_upload],
        verbose_name="Ijodiy portfolio (5–10 ta ijodiy ish, PDF / ZIP / Rasm)"
    )
    phone = models.CharField(max_length=50, verbose_name="Telefon raqami")
    telegram_link = models.CharField(max_length=300, blank=True, default='', verbose_name="Telegram link")
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='pending', verbose_name="Jarayon bosqichi (Holati)")
    decision_type = models.CharField(
        max_length=30,
        choices=DECISION_CHOICES,
        default='pending',
        verbose_name="Ekspert komissiyasi yakuniy xulosasi"
    )

    # 100 ballik baholash mezonlari (I-116 buyruq 4-ilova)
    score_subjects = models.PositiveIntegerField(
        default=0,
        validators=[MinValueValidator(0), MaxValueValidator(30)],
        verbose_name="1. O'quv rejasidagi fanlarning yaqinligi va mosligi (maks. 30 ball)"
    )
    score_competencies = models.PositiveIntegerField(
        default=0,
        validators=[MinValueValidator(0), MaxValueValidator(20)],
        verbose_name="2. Kasbiy kompetensiyalarning umumiyligi (maks. 20 ball)"
    )
    score_creative = models.PositiveIntegerField(
        default=0,
        validators=[MinValueValidator(0), MaxValueValidator(20)],
        verbose_name="3. Ijodiy kompetensiyalar va mahorat darajasi (maks. 20 ball)"
    )
    score_qualification = models.PositiveIntegerField(
        default=0,
        validators=[MinValueValidator(0), MaxValueValidator(10)],
        verbose_name="4. Diplomda ko'rsatilgan kvalifikatsiya nomi (maks. 10 ball)"
    )
    score_credits = models.PositiveIntegerField(
        default=0,
        validators=[MinValueValidator(0), MaxValueValidator(10)],
        verbose_name="5. O'zlashtirilgan kreditlar (o'quv soatlari) hajmi (maks. 10 ball)"
    )
    score_experience = models.PositiveIntegerField(
        default=0,
        validators=[MinValueValidator(0), MaxValueValidator(5)],
        verbose_name="6. Tegishli soha bo'yicha kasbiy ish staji (maks. 5 ball)"
    )
    score_portfolio = models.PositiveIntegerField(
        default=0,
        validators=[MinValueValidator(0), MaxValueValidator(5)],
        verbose_name="7. Ijodiy portfolio sifati (maks. 5 ball)"
    )
    total_score = models.PositiveIntegerField(
        default=0,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        verbose_name="Jami ball (100 ballik tizimda)"
    )
    admin_note = models.TextField(blank=True, verbose_name="Komissiya xulosasi / Izoh (Foydalanuvchiga ko'rinadi)")

    class Meta:
        verbose_name = "Ariza"
        verbose_name_plural = "Arizalar"
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        # Avtomatik jami ballni hisoblash
        calculated_total = (
            (self.score_subjects or 0) +
            (self.score_competencies or 0) +
            (self.score_creative or 0) +
            (self.score_qualification or 0) +
            (self.score_credits or 0) +
            (self.score_experience or 0) +
            (self.score_portfolio or 0)
        )
        self.total_score = min(100, calculated_total)

        # Agar ball kiritilgan bo'lsa va xulosa hali 'pending' bo'lsa, 3.3-band bo'yicha avtomatik xulosa belgilash
        if self.total_score > 0 and self.decision_type == 'pending':
            if self.total_score >= 80:
                self.decision_type = 'compatible'
            elif self.total_score >= 60:
                self.decision_type = 'conditional'
            else:
                self.decision_type = 'incompatible'

        super().save(*args, **kwargs)

        if not self.application_number and self.pk:
            prefix = 'QT' if self.application_type == 'retraining' else 'MO'
            year = self.created_at.year if self.created_at else timezone.now().year
            self.application_number = f"{prefix}-{year}-{self.pk:04d}"
            Application.objects.filter(pk=self.pk).update(application_number=self.application_number)

    def __str__(self):
        num = self.application_number or f"#{self.pk}"
        return f"{num} | {self.full_name} - {self.get_application_type_display()}"


class Listener(BaseModel):
    """Tinglovchilar (Sertifikat egasi) modeli - MO va QT"""
    RECORD_TYPE_CHOICES = [
        ('MO', 'Malaka oshirish (MO)'),
        ('QT', 'Qayta tayyorlash (QT)'),
    ]

    record_type = models.CharField(
        max_length=5,
        choices=RECORD_TYPE_CHOICES,
        default='MO',
        verbose_name="Sertifikat turi"
    )
    full_name = models.CharField(max_length=300, verbose_name="F.I.SH")
    workplace = models.CharField(max_length=500, blank=True, verbose_name="Ish joyi")
    course_type = models.CharField(max_length=300, blank=True, verbose_name="Yo'nalish")
    series = models.CharField(max_length=20, verbose_name="Seriya")
    number = models.CharField(max_length=50, verbose_name="Raqam")
    duration = models.CharField(max_length=200, blank=True, verbose_name="O'qish muddati (davri)")
    is_verified = models.BooleanField(default=True, verbose_name="Tasdiqlangan")

    class Meta:
        verbose_name = "Tinglovchi"
        verbose_name_plural = "Tinglovchilar (Sertifikatlar)"
        ordering = ['-created_at']
        unique_together = ['series', 'number']

    def __str__(self):
        return f"{self.full_name} - {self.series} {self.number}"

    def save(self, *args, **kwargs):
        # Ensure record_type is uppercase and valid
        if self.record_type:
            self.record_type = self.record_type.upper()
        if self.record_type not in ['MO', 'QT']:
            self.record_type = 'MO'

        # ALWAYS set series from record_type for consistent search
        self.series = self.record_type

        super().save(*args, **kwargs)


class TrainingPlanRecord(BaseModel):
    """Malaka oshirish rejasi (yillik reja) modeli"""
    ATTENDANCE_STATUS_CHOICES = [
        ('planned', 'Rejalashtirilgan'),
        ('completed', 'Muvaffaqiyatli yakunladi'),
        ('moved', "Boshqa oyga ko'chirildi"),
        ('excused_absent', "Uzrli sababga ko'ra kelmadi"),
        ('unexcused_absent', 'Umuman kelmadi'),
    ]

    plan_year = models.PositiveIntegerField(null=True, blank=True, db_index=True, verbose_name="Reja yili")
    plan_month = models.CharField(
        max_length=20,
        choices=MONTH_CHOICES,
        blank=True,
        default='',
        db_index=True,
        verbose_name="Oy",
    )
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")
    is_active = models.BooleanField(default=True, verbose_name="Faol (Saytda ko'rsatish)")
    full_name = models.CharField(max_length=300, verbose_name="F.I.SH")
    region = models.CharField(max_length=200, blank=True, default='', verbose_name="Viloyat")
    workplace = models.CharField(max_length=500, blank=True, default='', verbose_name="Ish joyi")
    course_name = models.CharField(max_length=500, blank=True, default='', verbose_name="Kurs nomi (Yo'nalish)")
    last_training_date = models.CharField(max_length=200, blank=True, default='', verbose_name="Oxirgi malaka oshirgan vaqti (Muddat)")
    attendance_status = models.CharField(
        max_length=32,
        choices=ATTENDANCE_STATUS_CHOICES,
        default='planned',
        db_index=True,
        verbose_name="Tinglovchi holati",
    )
    moved_to_year = models.PositiveIntegerField(null=True, blank=True, verbose_name="Ko'chirilgan yil")
    moved_to_month = models.CharField(
        max_length=20,
        choices=MONTH_CHOICES,
        blank=True,
        default='',
        verbose_name="Ko'chirilgan oy",
    )
    certificate_number = models.CharField(max_length=50, blank=True, default='', db_index=True, verbose_name="MO sertifikat raqami")
    status_note = models.CharField(max_length=500, blank=True, default='', verbose_name="Kichik izoh")
    status = models.CharField(max_length=100, blank=True, default='', verbose_name="Holati (Masalan: Rejalashtirilgan)")

    class Meta:
        verbose_name = "Malaka oshirish rejasi (Tinglovchi)"
        verbose_name_plural = "Malaka oshirish rejasi"
        ordering = ['-plan_year', 'order', 'id']

    @staticmethod
    def normalize_certificate_number(raw):
        import re
        cleaned = re.sub(r'\s+', '', str(raw or '')).upper()
        if cleaned.startswith('MO'):
            cleaned = cleaned[2:].lstrip('-:')
        return cleaned

    def get_status_display_uz(self):
        if self.attendance_status == 'completed':
            if self.certificate_number:
                return f"Muvaffaqiyatli yakunladi (MO {self.certificate_number})"
            return "Muvaffaqiyatli yakunladi"
        if self.attendance_status == 'moved':
            month_lbl = MONTH_LABEL_MAP.get(self.moved_to_month, self.moved_to_month.capitalize()) if self.moved_to_month else ''
            if self.moved_to_year and month_lbl:
                return f"{self.moved_to_year}-yil {month_lbl} oyiga ko'chirildi"
            if month_lbl:
                return f"{month_lbl} oyiga ko'chirildi"
            if self.moved_to_year:
                return f"{self.moved_to_year}-yilga ko'chirildi"
            return "Boshqa oyga ko'chirildi"
        return dict(self.ATTENDANCE_STATUS_CHOICES).get(self.attendance_status, 'Rejalashtirilgan')

    def save(self, *args, **kwargs):
        old_cert = ''
        if self.pk:
            old_cert = (
                TrainingPlanRecord.objects
                .filter(pk=self.pk)
                .values_list('certificate_number', flat=True)
                .first()
                or ''
            )

        self.full_name = clean_person_name(self.full_name)
        self.workplace = clean_workplace_text(self.workplace)
        if self.region:
            self.region = normalize_region(self.region)[1]
        if self.course_name:
            self.course_name = normalize_direction(self.course_name)[1]

        if not self.attendance_status:
            self.attendance_status = 'planned'
        if self.attendance_status != 'moved':
            self.moved_to_year = None
            self.moved_to_month = ''
        if self.attendance_status == 'completed':
            self.certificate_number = self.normalize_certificate_number(self.certificate_number)
            self.status_note = ''
        else:
            self.certificate_number = ''
            self.status_note = (self.status_note or '').strip()
        self.status = self.get_status_display_uz()

        if (not self.plan_year or not self.plan_month) and self.last_training_date:
            parsed_year, parsed_month = parse_year_and_month(
                self.last_training_date,
                default_year=self.plan_year,
            )
            if not self.plan_year and parsed_year:
                self.plan_year = parsed_year
            if not self.plan_month and parsed_month:
                self.plan_month = parsed_month

        if self.plan_year and self.plan_month:
            month_label = MONTH_LABEL_MAP.get(self.plan_month, self.plan_month.capitalize())
            self.last_training_date = f"{self.plan_year}-yil {month_label}"

        super().save(*args, **kwargs)

        if old_cert and (old_cert != self.certificate_number or not self.is_active or self.attendance_status != 'completed'):
            still_used = TrainingPlanRecord.objects.filter(
                is_active=True,
                attendance_status='completed',
                certificate_number=old_cert,
            ).exists()
            if not still_used:
                Listener.objects.filter(
                    series='MO',
                    number=old_cert,
                    full_name=self.full_name,
                ).delete()

        if self.is_active and self.attendance_status == 'completed' and self.certificate_number:
            Listener.objects.update_or_create(
                series='MO',
                number=self.certificate_number,
                defaults={
                    'record_type': 'MO',
                    'full_name': self.full_name,
                    'workplace': self.workplace,
                    'course_type': self.course_name,
                    'duration': self.last_training_date,
                    'is_verified': True,
                },
            )

    def delete(self, *args, **kwargs):
        old_cert = self.certificate_number
        person_name = self.full_name
        result = super().delete(*args, **kwargs)
        if old_cert:
            still_used = TrainingPlanRecord.objects.filter(
                is_active=True,
                attendance_status='completed',
                certificate_number=old_cert,
            ).exists()
            if not still_used:
                Listener.objects.filter(
                    series='MO',
                    number=old_cert,
                    full_name=person_name,
                ).delete()
        return result

    def __str__(self):
        period = (
            f"{self.plan_year}-yil {MONTH_LABEL_MAP.get(self.plan_month, self.plan_month)}"
            if self.plan_year and self.plan_month
            else (self.last_training_date or '')
        )
        return f"{self.full_name} - {self.course_name} ({period})" if period else f"{self.full_name} - {self.course_name}"


class TrainingPlanCalendar(TrainingPlanRecord):
    """Admin panelda yillik rejani kalendar ko'rinishida ko'rish va yuklash uchun bo'lim."""

    class Meta:
        proxy = True
        verbose_name = "Yillik reja (Kalendar va yuklash)"
        verbose_name_plural = "Yillik reja (Kalendar va yuklash)"


class Teacher(BaseModel):
    """O'qituvchilar modeli"""
    full_name = models.CharField(max_length=300, verbose_name="F.I.SH")
    position = models.CharField(max_length=200, verbose_name="Lavozimi")
    position_ru = models.CharField(max_length=200, blank=True, default='', verbose_name="Lavozimi (RU)")
    position_en = models.CharField(max_length=200, blank=True, default='', verbose_name="Lavozimi (EN)")
    degree = models.CharField(max_length=200, blank=True, verbose_name="Ilmiy darajasi")
    degree_ru = models.CharField(max_length=200, blank=True, default='', verbose_name="Ilmiy darajasi (RU)")
    degree_en = models.CharField(max_length=200, blank=True, default='', verbose_name="Ilmiy darajasi (EN)")
    title = models.CharField(max_length=200, blank=True, verbose_name="Unvoni")
    title_ru = models.CharField(max_length=200, blank=True, default='', verbose_name="Unvoni (RU)")
    title_en = models.CharField(max_length=200, blank=True, default='', verbose_name="Unvoni (EN)")
    awards = models.CharField(max_length=300, blank=True, verbose_name="Davlat mukofotlari")
    awards_ru = models.CharField(max_length=300, blank=True, default='', verbose_name="Davlat mukofotlari (RU)")
    awards_en = models.CharField(max_length=300, blank=True, default='', verbose_name="Davlat mukofotlari (EN)")
    biography = models.TextField(blank=True, verbose_name="Biografiyasi")
    biography_ru = models.TextField(blank=True, default='', verbose_name="Biografiyasi (RU)")
    biography_en = models.TextField(blank=True, default='', verbose_name="Biografiyasi (EN)")
    photo = models.ImageField(
        upload_to=generate_unique_filename,
        blank=True,
        null=True,
        verbose_name="Rasm"
    )
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")
    is_active = models.BooleanField(default=True, verbose_name="Faol")

    class Meta:
        verbose_name = "O'qituvchi"
        verbose_name_plural = "O'qituvchilar"
        ordering = ['order', 'full_name']

    def save(self, *args, **kwargs):
        if not getattr(self, 'position_ru', '') or not getattr(self, 'position_en', '') or \
           not getattr(self, 'degree_ru', '') or not getattr(self, 'degree_en', '') or \
           not getattr(self, 'title_ru', '') or not getattr(self, 'title_en', '') or \
           not getattr(self, 'awards_ru', '') or not getattr(self, 'awards_en', '') or \
           not getattr(self, 'biography_ru', '') or not getattr(self, 'biography_en', ''):
            try:
                import urllib.request
                import urllib.parse
                import json
                import re

                def strip_html(text):
                    if not text: return ""
                    return re.sub(r'<[^>]+>', ' ', text).strip()

                def translate_text(text, target):
                    plain = strip_html(text)
                    if not plain:
                        return ''
                    try:
                        url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=uz&tl={target}&dt=t&q=" + urllib.parse.quote(plain)
                        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                        res = urllib.request.urlopen(req, timeout=5)
                        data = json.loads(res.read())
                        return "".join([d[0] for d in data[0] if d[0]])
                    except Exception as e:
                        print("Direct translation error:", e)
                        return ''

                fields = []
                for f in fields:
                    val = getattr(self, f, '')
                    if val:
                        if not getattr(self, f'{f}_ru', ''):
                            setattr(self, f'{f}_ru', translate_text(val, 'ru') or '')
                        if not getattr(self, f'{f}_en', ''):
                            setattr(self, f'{f}_en', translate_text(val, 'en') or '')
            except Exception as e:
                print(f"Teacher translation failed: {e}")
        super().save(*args, **kwargs)


    def __str__(self):
        return self.full_name


class Personnel(BaseModel):
    """Xodimlar modeli"""
    CATEGORY_CHOICES = [
        ('leadership', 'Rahbariyat'),
        ('staff', 'Markaziy apparat'),
    ]

    full_name = models.CharField(max_length=300, verbose_name="F.I.SH")
    position = models.CharField(max_length=200, verbose_name="Lavozimi")
    position_ru = models.CharField(max_length=200, blank=True, default='', verbose_name="Lavozimi (RU)")
    position_en = models.CharField(max_length=200, blank=True, default='', verbose_name="Lavozimi (EN)")
    phone = models.CharField(max_length=50, blank=True, verbose_name="Telefon")
    email = models.EmailField(blank=True, verbose_name="Elektron pochta")
    reception_hours = models.CharField(max_length=200, blank=True, verbose_name="Qabul soatlari")
    photo = models.ImageField(
        upload_to=generate_unique_filename,
        blank=True,
        null=True,
        verbose_name="Rasm"
    )
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default='staff',
        verbose_name="Kategoriya"
    )
    duties = models.TextField(blank=True, verbose_name="Lavozim vazifasi")
    duties_ru = models.TextField(blank=True, default='', verbose_name="Lavozim vazifasi (RU)")
    duties_en = models.TextField(blank=True, default='', verbose_name="Lavozim vazifasi (EN)")
    biography = models.TextField(blank=True, verbose_name="Biografiyasi")
    biography_ru = models.TextField(blank=True, default='', verbose_name="Biografiyasi (RU)")
    biography_en = models.TextField(blank=True, default='', verbose_name="Biografiyasi (EN)")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")
    is_active = models.BooleanField(default=True, verbose_name="Faol")

    class Meta:
        verbose_name = "Xodim"
        verbose_name_plural = "Xodimlar"
        ordering = ['order', 'full_name']

    def save(self, *args, **kwargs):
        # Clean Cyrillic HTML tags
        for f in ['duties', 'duties_ru', 'duties_en', 'biography', 'biography_ru', 'biography_en']:
            v = getattr(self, f, '')
            if v:
                v_clean = (v.replace('<ул>', '<ul>').replace('</ул>', '</ul>')
                            .replace('<ли>', '<li>').replace('</ли>', '</li>')
                            .replace('<п>', '<p>').replace('</п>', '</p>'))
                if v_clean != v:
                    setattr(self, f, v_clean)

        if not getattr(self, 'position_ru', '') or not getattr(self, 'position_en', '') or not getattr(self, 'duties_ru', '') or not getattr(self, 'duties_en', '') or not getattr(self, 'biography_ru', '') or not getattr(self, 'biography_en', ''):
            try:
                import urllib.request
                import urllib.parse
                import json
                import re

                def strip_html(text):
                    if not text: return ""
                    return re.sub(r'<[^>]+>', ' ', text).strip()

                def translate_text(text, target):
                    plain = strip_html(text)
                    if not plain:
                        return ''
                    try:
                        url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=uz&tl={target}&dt=t&q=" + urllib.parse.quote(plain)
                        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                        res = urllib.request.urlopen(req, timeout=5)
                        data = json.loads(res.read())
                        return "".join([d[0] for d in data[0] if d[0]])
                    except Exception as e:
                        print("Direct translation error:", e)
                        return ''

                fields = ['position', 'duties', 'biography']
                for f in fields:
                    val = getattr(self, f, '')
                    if val:
                        if not getattr(self, f'{f}_ru', ''):
                            setattr(self, f'{f}_ru', translate_text(val, 'ru') or '')
                        if not getattr(self, f'{f}_en', ''):
                            setattr(self, f'{f}_en', translate_text(val, 'en') or '')
            except Exception as e:
                print(f"Personnel translation failed: {e}")
        super().save(*args, **kwargs)


    def __str__(self):
        return f"{self.full_name} - {self.position}"


class Course(BaseModel):
    """Kurslar modeli"""
    TYPE_CHOICES = [
        ('professional_development', 'Malaka oshirish'),
        ('retraining', 'Qayta tayyorlash'),
        ('short_professional_development', 'Qisqa malaka oshirish'),
        ('profession_learning', "Kasb o'rganish"),
    ]

    title = models.CharField(max_length=500, verbose_name="Kurs nomi")
    title_ru = models.CharField(max_length=500, blank=True, default='', verbose_name="Kurs nomi (RU)")
    title_en = models.CharField(max_length=500, blank=True, default='', verbose_name="Kurs nomi (EN)")
    course_type = models.CharField(
        max_length=30,
        choices=TYPE_CHOICES,
        default='professional_development',
        verbose_name="Kurs turi"
    )
    duration = models.CharField(max_length=100, blank=True, verbose_name="Davomiyligi")
    description = models.TextField(blank=True, verbose_name="Tavsif")
    description_ru = models.TextField(blank=True, default='', verbose_name="Tavsif (RU)")
    description_en = models.TextField(blank=True, default='', verbose_name="Tavsif (EN)")
    phone_numbers = models.CharField(max_length=500, blank=True, verbose_name="Telefon raqamlari")
    email = models.EmailField(blank=True, verbose_name="Elektron pochta")
    telegram_link = models.URLField(blank=True, verbose_name="Telegram havola")
    photo = models.ImageField(
        upload_to=generate_unique_filename,
        blank=True,
        null=True,
        verbose_name="Kurs rasmi"
    )
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")

    class Meta:
        verbose_name = "Kurs"
        verbose_name_plural = "Kurslar"
        ordering = ['order', 'title']

    def save(self, *args, **kwargs):
        if not getattr(self, 'title_ru', '') or not getattr(self, 'title_en', '') or not getattr(self, 'description_ru', '') or not getattr(self, 'description_en', ''):
            try:
                import urllib.request
                import urllib.parse
                import json
                import re

                def strip_html(text):
                    if not text: return ""
                    return re.sub(r'<[^>]+>', ' ', text).strip()

                def translate_text(text, target):
                    plain = strip_html(text)
                    if not plain:
                        return ''
                    try:
                        url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=uz&tl={target}&dt=t&q=" + urllib.parse.quote(plain)
                        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                        res = urllib.request.urlopen(req, timeout=5)
                        data = json.loads(res.read())
                        return "".join([d[0] for d in data[0] if d[0]])
                    except Exception as e:
                        print("Direct translation error:", e)
                        return ''

                fields = []
                for f in fields:
                    val = getattr(self, f, '')
                    if val:
                        if not getattr(self, f'{f}_ru', ''):
                            setattr(self, f'{f}_ru', translate_text(val, 'ru') or '')
                        if not getattr(self, f'{f}_en', ''):
                            setattr(self, f'{f}_en', translate_text(val, 'en') or '')
            except Exception as e:
                print(f"Course translation failed: {e}")
        super().save(*args, **kwargs)


    def __str__(self):
        return self.title


class JournalIssue(BaseModel):
    """Ilmiy jurnal sonlari modeli"""
    year = models.CharField(max_length=10, verbose_name="Yil")
    issue_number = models.CharField(max_length=20, blank=True, verbose_name="Son raqami")
    pdf_file = models.FileField(
        upload_to=generate_unique_filename,
        verbose_name="PDF fayl"
    )
    thumbnail = models.ImageField(
        upload_to=generate_unique_filename,
        blank=True,
        null=True,
        verbose_name="Muqova rasmi"
    )
    is_active = models.BooleanField(default=True, verbose_name="Faol")

    class Meta:
        verbose_name = "Jurnal soni"
        verbose_name_plural = "Jurnal sonlari"
        ordering = ['-year', '-created_at']

    def save(self, *args, **kwargs):
        if self.year:
            import re
            m = re.search(r'\d{4}', str(self.year))
            self.year = m.group(0) if m else str(self.year).strip()
        if self.issue_number:
            import re
            m = re.search(r'\d+', str(self.issue_number))
            self.issue_number = f"{m.group(0)}-son" if m else str(self.issue_number).strip()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Jurnal {self.year} #{self.issue_number}"


class Document(BaseModel):
    """Hujjatlar modeli"""
    CATEGORY_CHOICES = [
        ('regulatory', "Me'yoriy hujjatlar"),
        ('plan', 'Ish rejalari'),
        ('open_data', "Ochiq ma'lumotlar"),
        ('library', 'Kutubxona'),
    ]

    title = models.CharField(max_length=500, verbose_name="Hujjat nomi")
    title_ru = models.CharField(max_length=500, blank=True, default='', verbose_name="Hujjat nomi (RU)")
    title_en = models.CharField(max_length=500, blank=True, default='', verbose_name="Hujjat nomi (EN)")
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default='open_data',
        verbose_name="Kategoriya"
    )
    file = models.FileField(
        upload_to=generate_unique_filename,
        validators=[FileExtensionValidator(allowed_extensions=['pdf', 'doc', 'docx', 'xls', 'xlsx', 'zip', 'rar']), validate_safe_upload],
        verbose_name="Fayl"
    )
    cover_image = models.ImageField(
        upload_to=generate_unique_filename,
        blank=True,
        null=True,
        verbose_name="Hujjat muqova rasmi"
    )
    is_active = models.BooleanField(default=True, verbose_name="Faol")

    class Meta:
        verbose_name = "Hujjat"
        verbose_name_plural = "Hujjatlar"
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if not getattr(self, 'title_ru', '') or not getattr(self, 'title_en', ''):
            try:
                import urllib.request
                import urllib.parse
                import json
                import re

                def strip_html(text):
                    if not text: return ""
                    return re.sub(r'<[^>]+>', ' ', text).strip()

                def translate_text(text, target):
                    plain = strip_html(text)
                    if not plain:
                        return ''
                    try:
                        url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=uz&tl={target}&dt=t&q=" + urllib.parse.quote(plain)
                        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                        res = urllib.request.urlopen(req, timeout=5)
                        data = json.loads(res.read())
                        return "".join([d[0] for d in data[0] if d[0]])
                    except Exception as e:
                        print("Direct translation error:", e)
                        return ''

                fields = []
                for f in fields:
                    val = getattr(self, f, '')
                    if val:
                        if not getattr(self, f'{f}_ru', ''):
                            setattr(self, f'{f}_ru', translate_text(val, 'ru') or '')
                        if not getattr(self, f'{f}_en', ''):
                            setattr(self, f'{f}_en', translate_text(val, 'en') or '')
            except Exception as e:
                print(f"Document translation failed: {e}")
        super().save(*args, **kwargs)


    def __str__(self):
        return self.title


class Statistics(BaseModel):
    """Statistika modeli (faqat bitta yozuv bo'ladi)"""
    total_pedagogs = models.PositiveIntegerField(default=0, verbose_name="Umumiy pedagoglar soni")
    professors = models.PositiveIntegerField(default=0, verbose_name="Professorlar soni")
    dotsents = models.PositiveIntegerField(default=0, verbose_name="Dotsentlar soni")
    academics = models.PositiveIntegerField(default=0, verbose_name="Akademiklar soni")
    potential = models.PositiveIntegerField(
        default=0,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        verbose_name="Ilmiy salohiyat (%)"
    )

    class Meta:
        verbose_name = "Statistika"
        verbose_name_plural = "Statistika"

    def __str__(self):
        return "Markaz Statistikasi"

    @classmethod
    def get_instance(cls):
        instance, created = cls.objects.get_or_create(pk=1)
        return instance


class YearlyStatistics(BaseModel):
    """Yillik statistika modeli"""
    year = models.CharField(max_length=10, unique=True, verbose_name="Yil")
    professional_development_count = models.PositiveIntegerField(
        default=0,
        verbose_name="Malaka oshirish soni"
    )
    retraining_count = models.PositiveIntegerField(
        default=0,
        verbose_name="Qayta tayyorlash soni"
    )

    class Meta:
        verbose_name = "Yillik statistika"
        verbose_name_plural = "Yillik statistikalar"
        ordering = ['-year']

    def __str__(self):
        return f"Statistika {self.year}"


class AppContent(BaseModel):
    """Markaz haqida ma'lumotlar (singleton model)"""
    # Umumiy ma'lumot
    history = models.TextField(blank=True, verbose_name="Umumiy ma'lumot")
    history_ru = models.TextField(blank=True, default='', verbose_name="Umumiy ma'lumot (RU)")
    history_en = models.TextField(blank=True, default='', verbose_name="Umumiy ma'lumot (EN)")

    # Markaz tuzilmasi
    structure = models.TextField(blank=True, verbose_name="Tuzilma haqida matn")
    structure_ru = models.TextField(blank=True, default='', verbose_name="Tuzilma haqida matn (RU)")
    structure_en = models.TextField(blank=True, default='', verbose_name="Tuzilma haqida matn (EN)")
    structure_image = models.ImageField(
        upload_to=generate_unique_filename,
        blank=True,
        null=True,
        verbose_name="Tuzilma rasmi"
    )

    # Tinglovchilar uchun eslatmalar
    student_notes = models.TextField(blank=True, verbose_name="Tinglovchilar uchun eslatma")
    student_notes_ru = models.TextField(blank=True, default='', verbose_name="Tinglovchilar uchun eslatma (RU)")
    student_notes_en = models.TextField(blank=True, default='', verbose_name="Tinglovchilar uchun eslatma (EN)")

    # Aloqa ma'lumotlari
    contact_info = models.TextField(blank=True, verbose_name="Aloqa ma'lumotlari")
    address = models.TextField(blank=True, verbose_name="Manzil")
    map_embed_url = models.URLField(blank=True, verbose_name="Google xarita havolasi")
    site_name = models.CharField(max_length=300, blank=True, verbose_name="Sayt nomi")
    site_name_ru = models.CharField(max_length=300, blank=True, default='', verbose_name="Sayt nomi (RU)")
    site_name_en = models.CharField(max_length=300, blank=True, default='', verbose_name="Sayt nomi (EN)")
    header_logo = models.ImageField(
        upload_to=generate_unique_filename,
        blank=True,
        null=True,
        verbose_name="Yuqori navbar logotipi"
    )
    footer_logo = models.ImageField(
        upload_to=generate_unique_filename,
        blank=True,
        null=True,
        verbose_name="Pastki navbar logotipi"
    )
    hero_video_url = models.URLField(blank=True, verbose_name="Hero banner video havolasi")

    class Meta:
        verbose_name = "Markaz haqida"
        verbose_name_plural = "Markaz haqida"

    def save(self, *args, **kwargs):
        if not self.history_ru or not self.history_en or not self.structure_ru or not self.structure_en or not self.student_notes_ru or not self.student_notes_en or not self.site_name_ru or not self.site_name_en:
            try:
                import urllib.request
                import urllib.parse
                import json
                import re

                def strip_html(text):
                    if not text: return ""
                    return re.sub(r'<[^>]+>', ' ', text).strip()

                def translate_text(text, target):
                    plain = strip_html(text)
                    if not plain:
                        return ''
                    try:
                        url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=uz&tl={target}&dt=t&q=" + urllib.parse.quote(plain)
                        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                        res = urllib.request.urlopen(req, timeout=5)
                        data = json.loads(res.read())
                        return "".join([d[0] for d in data[0] if d[0]])
                    except Exception as e:
                        print("Direct translation error:", e)
                        return ''

                fields = []
                for f in fields:
                    val = getattr(self, f, '')
                    if val:
                        if not getattr(self, f'{f}_ru', ''):
                            setattr(self, f'{f}_ru', translate_text(val, 'ru') or '')
                        if not getattr(self, f'{f}_en', ''):
                            setattr(self, f'{f}_en', translate_text(val, 'en') or '')
            except Exception as e:
                print(f"AppContent translation failed: {e}")
        super().save(*args, **kwargs)

    def __str__(self):
        return "Markaz haqida ma'lumotlar"

    @classmethod
    def get_instance(cls):
        instance, created = cls.objects.get_or_create(pk=1)
        return instance


class JournalSettings(BaseModel):
    """Ilmiy jurnal sozlamalari (singleton model)"""
    # Maqola berish tartibi
    article_rules_text = models.TextField(blank=True, verbose_name="Maqola berish tartibi matni")
    article_rules_text_ru = models.TextField(blank=True, default='', verbose_name="Maqola berish tartibi matni (RU)")
    article_rules_text_en = models.TextField(blank=True, default='', verbose_name="Maqola berish tartibi matni (EN)")
    article_rules_pdf = models.FileField(
        upload_to=generate_unique_filename,
        blank=True,
        null=True,
        verbose_name="Maqola berish tartibi (PDF)"
    )

    # Jurnal haqida
    about_journal = models.TextField(blank=True, verbose_name="Jurnal haqida")
    about_journal_ru = models.TextField(blank=True, default='', verbose_name="Jurnal haqida (RU)")
    about_journal_en = models.TextField(blank=True, default='', verbose_name="Jurnal haqida (EN)")
    phone = models.CharField(max_length=100, blank=True, verbose_name="Telefon")
    editorial_address = models.TextField(blank=True, verbose_name="Tahririyat manzili")
    email = models.EmailField(blank=True, verbose_name="Email")
    telegram_primary = models.URLField(blank=True, verbose_name="Telegram havola 1")
    telegram_secondary = models.URLField(blank=True, verbose_name="Telegram havola 2")
    instagram = models.URLField(blank=True, verbose_name="Instagram havola")
    facebook = models.URLField(blank=True, verbose_name="Facebook havola")

    class Meta:
        verbose_name = "Jurnal sozlamalari"
        verbose_name_plural = "Jurnal sozlamalari"

    def save(self, *args, **kwargs):
        if not getattr(self, 'article_rules_text_ru', '') or not getattr(self, 'article_rules_text_en', '') or not getattr(self, 'about_journal_ru', '') or not getattr(self, 'about_journal_en', ''):
            try:
                import urllib.request
                import urllib.parse
                import json
                import re

                def strip_html(text):
                    if not text: return ""
                    return re.sub(r'<[^>]+>', ' ', text).strip()

                def translate_text(text, target):
                    plain = strip_html(text)
                    if not plain:
                        return ''
                    try:
                        url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=uz&tl={target}&dt=t&q=" + urllib.parse.quote(plain)
                        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                        res = urllib.request.urlopen(req, timeout=5)
                        data = json.loads(res.read())
                        return "".join([d[0] for d in data[0] if d[0]])
                    except Exception as e:
                        print("Direct translation error:", e)
                        return ''

                fields = []
                for f in fields:
                    val = getattr(self, f, '')
                    if val:
                        if not getattr(self, f'{f}_ru', ''):
                            setattr(self, f'{f}_ru', translate_text(val, 'ru') or '')
                        if not getattr(self, f'{f}_en', ''):
                            setattr(self, f'{f}_en', translate_text(val, 'en') or '')
            except Exception as e:
                print(f"JournalSettings translation failed: {e}")
        super().save(*args, **kwargs)


    def __str__(self):
        return "Ilmiy jurnal sozlamalari"

    @classmethod
    def get_instance(cls):
        instance, created = cls.objects.get_or_create(pk=1)
        return instance


class AppHeroImage(BaseModel):
    """Bosh sahifa hero slider rasmlari."""
    content = models.ForeignKey(AppContent, on_delete=models.CASCADE, related_name='hero_images', verbose_name="Kontent")
    image = models.ImageField(upload_to=generate_unique_filename, verbose_name="Hero banner rasmi")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")

    class Meta:
        verbose_name = "Hero banner rasmi"
        verbose_name_plural = "Hero banner rasmlari"
        ordering = ['order', '-created_at']

    def __str__(self):
        return f"Hero rasm #{self.order}"


class InternationalSettings(BaseModel):
    """Xalqaro aloqalar sahifasi uchun umumiy sozlamalar."""
    hero_title = models.CharField(max_length=300, blank=True, verbose_name="Hero sarlavha")
    hero_title_ru = models.CharField(max_length=300, blank=True, default='', verbose_name="Hero sarlavha (RU)")
    hero_title_en = models.CharField(max_length=300, blank=True, default='', verbose_name="Hero sarlavha (EN)")
    hero_description = models.TextField(blank=True, verbose_name="Hero tavsif")
    hero_description_ru = models.TextField(blank=True, default='', verbose_name="Hero tavsif (RU)")
    hero_description_en = models.TextField(blank=True, default='', verbose_name="Hero tavsif (EN)")
    about_text = models.TextField(blank=True, verbose_name="Bo'lim matni")
    about_text_ru = models.TextField(blank=True, default='', verbose_name="Bo'lim matni (RU)")
    about_text_en = models.TextField(blank=True, default='', verbose_name="Bo'lim matni (EN)")

    class Meta:
        verbose_name = "Xalqaro aloqalar sozlamasi"
        verbose_name_plural = "Xalqaro aloqalar sozlamalari"

    def save(self, *args, **kwargs):
        if not getattr(self, 'hero_title_ru', '') or not getattr(self, 'hero_title_en', '') or not getattr(self, 'hero_description_ru', '') or not getattr(self, 'hero_description_en', '') or not getattr(self, 'about_text_ru', '') or not getattr(self, 'about_text_en', ''):
            try:
                import urllib.request
                import urllib.parse
                import json
                import re

                def strip_html(text):
                    if not text: return ""
                    return re.sub(r'<[^>]+>', ' ', text).strip()

                def translate_text(text, target):
                    plain = strip_html(text)
                    if not plain:
                        return ''
                    try:
                        url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=uz&tl={target}&dt=t&q=" + urllib.parse.quote(plain)
                        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                        res = urllib.request.urlopen(req, timeout=5)
                        data = json.loads(res.read())
                        return "".join([d[0] for d in data[0] if d[0]])
                    except Exception as e:
                        print("Direct translation error:", e)
                        return ''

                fields = []
                for f in fields:
                    val = getattr(self, f, '')
                    if val:
                        if not getattr(self, f'{f}_ru', ''):
                            setattr(self, f'{f}_ru', translate_text(val, 'ru') or '')
                        if not getattr(self, f'{f}_en', ''):
                            setattr(self, f'{f}_en', translate_text(val, 'en') or '')
            except Exception as e:
                print(f"InternationalSettings translation failed: {e}")
        super().save(*args, **kwargs)


    def __str__(self):
        return "Xalqaro aloqalar sozlamalari"

    @classmethod
    def get_instance(cls):
        instance, created = cls.objects.get_or_create(pk=1)
        return instance


class InternationalPartner(BaseModel):
    """Xalqaro hamkor tashkilotlar."""
    name = models.CharField(max_length=250, verbose_name="Hamkor nomi")
    country = models.CharField(max_length=120, blank=True, verbose_name="Davlat")
    description = models.TextField(blank=True, verbose_name="Tavsif")
    photo = models.ImageField(
        upload_to=generate_unique_filename,
        blank=True,
        null=True,
        verbose_name="Hamkor fotosi"
    )
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")
    is_active = models.BooleanField(default=True, verbose_name="Faol")

    class Meta:
        verbose_name = "Xalqaro hamkor"
        verbose_name_plural = "Xalqaro hamkorlar"
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class InternationalProject(BaseModel):
    """Xalqaro loyihalar."""
    STATUS_CHOICES = [
        ('planned', 'Rejalashtirilgan'),
        ('ongoing', 'Davom etmoqda'),
        ('completed', 'Yakunlangan'),
    ]

    title = models.CharField(max_length=300, verbose_name="Loyiha nomi")
    title_ru = models.CharField(max_length=300, blank=True, default='', verbose_name="Loyiha nomi (RU)")
    title_en = models.CharField(max_length=300, blank=True, default='', verbose_name="Loyiha nomi (EN)")
    
    description = models.TextField(blank=True, default='', verbose_name="Loyiha tavsifi")
    description_ru = models.TextField(blank=True, default='', verbose_name="Loyiha tavsifi (RU)")
    description_en = models.TextField(blank=True, default='', verbose_name="Loyiha tavsifi (EN)")
    description = models.TextField(blank=True, verbose_name="Tavsif")
    description_ru = models.TextField(blank=True, default='', verbose_name="Tavsif (RU)")
    description_en = models.TextField(blank=True, default='', verbose_name="Tavsif (EN)")
    partners_text = models.CharField(max_length=500, blank=True, verbose_name="Hamkorlar")
    start_date = models.DateField(verbose_name="Boshlanish sanasi")
    end_date = models.DateField(blank=True, null=True, verbose_name="Tugash sanasi")
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='ongoing',
        verbose_name="Holati"
    )
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")
    is_active = models.BooleanField(default=True, verbose_name="Faol")

    class Meta:
        verbose_name = "Xalqaro loyiha"
        verbose_name_plural = "Xalqaro loyihalar"
        ordering = ['order', '-start_date']

    def save(self, *args, **kwargs):
        if not getattr(self, 'title_ru', '') or not getattr(self, 'title_en', '') or not getattr(self, 'description_ru', '') or not getattr(self, 'description_en', ''):
            try:
                import urllib.request
                import urllib.parse
                import json
                import re

                def strip_html(text):
                    if not text: return ""
                    return re.sub(r'<[^>]+>', ' ', text).strip()

                def translate_text(text, target):
                    plain = strip_html(text)
                    if not plain:
                        return ''
                    try:
                        url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=uz&tl={target}&dt=t&q=" + urllib.parse.quote(plain)
                        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                        res = urllib.request.urlopen(req, timeout=5)
                        data = json.loads(res.read())
                        return "".join([d[0] for d in data[0] if d[0]])
                    except Exception as e:
                        print("Direct translation error:", e)
                        return ''

                fields = []
                for f in fields:
                    val = getattr(self, f, '')
                    if val:
                        if not getattr(self, f'{f}_ru', ''):
                            setattr(self, f'{f}_ru', translate_text(val, 'ru') or '')
                        if not getattr(self, f'{f}_en', ''):
                            setattr(self, f'{f}_en', translate_text(val, 'en') or '')
            except Exception as e:
                print(f"InternationalProject translation failed: {e}")
        super().save(*args, **kwargs)


    def __str__(self):
        return self.title


class InternationalProjectImage(BaseModel):
    """Xalqaro loyiha rasmlari."""
    project = models.ForeignKey(
        InternationalProject,
        on_delete=models.CASCADE,
        related_name='images',
        verbose_name="Loyiha"
    )
    image = models.ImageField(upload_to=generate_unique_filename, verbose_name="Rasm")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")

    class Meta:
        verbose_name = "Loyiha rasmi"
        verbose_name_plural = "Loyiha rasmlari"
        ordering = ['order', 'created_at']

    def __str__(self):
        return f"{self.project.title} - {self.order}"


class InternationalMedia(BaseModel):
    """Xalqaro sahifa media modullari."""
    MEDIA_TYPE_CHOICES = [
        ('photo', 'Foto'),
        ('video', 'Video'),
    ]

    title = models.CharField(max_length=300, verbose_name="Sarlavha")
    description = models.TextField(blank=True, verbose_name="Tavsif")
    media_type = models.CharField(
        max_length=20,
        choices=MEDIA_TYPE_CHOICES,
        default='photo',
        verbose_name="Media turi"
    )
    image = models.ImageField(
        upload_to=generate_unique_filename,
        blank=True,
        null=True,
        verbose_name="Rasm"
    )
    youtube_url = models.URLField(blank=True, verbose_name="YouTube havola")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib")
    is_active = models.BooleanField(default=True, verbose_name="Faol")

    class Meta:
        verbose_name = "Xalqaro media"
        verbose_name_plural = "Xalqaro media"
        ordering = ['order', '-created_at']

    def __str__(self):
        return f"{self.get_media_type_display()}: {self.title}"
# -- New Models Appended --

class Department(BaseModel):
    """Bo'limlar"""
    name = models.CharField(max_length=200, verbose_name="Bo'lim nomi")
    name_ru = models.CharField(max_length=200, blank=True, default='', verbose_name="Bo'lim nomi (RU)")
    name_en = models.CharField(max_length=200, blank=True, default='', verbose_name="Bo'lim nomi (EN)")
    
    icon_name = models.CharField(max_length=50, blank=True, verbose_name="Ikonka nomi (Frontend uchun)")
    color_classes = models.CharField(max_length=100, blank=True, verbose_name="Rang sinflari (Frontend uchun)")
    
    description = models.TextField(blank=True, verbose_name="Qisqacha ta'rif", help_text="Bo'lim haqida banner ostida chiqadigan qisqacha ma'lumot.")
    description_ru = models.TextField(blank=True, default='', verbose_name="Qisqacha ta'rif (RU)", help_text="Ruscha qisqacha ta'rif.")
    description_en = models.TextField(blank=True, default='', verbose_name="Qisqacha ta'rif (EN)", help_text="Inglizcha qisqacha ta'rif.")
    
    
    detail_text = models.TextField(blank=True, verbose_name="Batafsil ma'lumot (Qilingan ishlar)", help_text="DIQQAT: Matndagi sarlavhalarni H3 (Heading 3) yoki Qalin (Bold) formatda yozsangiz, saytda ular chiroyli ochilib-yopiladigan akordeon kartalarga aylanadi.")
    detail_text_ru = models.TextField(blank=True, default='', verbose_name="Batafsil ma'lumot (RU)", help_text="Ruscha batafsil ma'lumot. H3 yoki Bold sarlavhalar ishlating.")
    detail_text_en = models.TextField(blank=True, default='', verbose_name="Batafsil ma'lumot (EN)", help_text="Inglizcha batafsil ma'lumot. H3 yoki Bold sarlavhalar ishlating.")
    
    order = models.IntegerField(default=0, verbose_name="Tartib raqami", help_text="Bo'limlar ro'yxatidagi tartibi.")

    class Meta:
        verbose_name = "Bo'lim"
        verbose_name_plural = "Bo'limlar"
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not getattr(self, 'name_ru', '') or not getattr(self, 'name_en', '') or \
           not getattr(self, 'description_ru', '') or not getattr(self, 'description_en', '') or \
           not getattr(self, 'detail_text_ru', '') or not getattr(self, 'detail_text_en', ''):
            try:
                import urllib.request
                import urllib.parse
                import json
                import re

                def strip_html(text):
                    if not text: return ""
                    return re.sub(r'<[^>]+>', ' ', text).strip()

                def translate_text(text, target):
                    plain = strip_html(text)
                    if not plain:
                        return ''
                    try:
                        url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=uz&tl={target}&dt=t&q=" + urllib.parse.quote(plain)
                        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                        res = urllib.request.urlopen(req, timeout=5)
                        data = json.loads(res.read())
                        return "".join([d[0] for d in data[0] if d[0]])
                    except Exception as e:
                        print("Direct translation error:", e)
                        return ''

                fields = ['name', 'description', 'detail_text']
                for f in fields:
                    val = getattr(self, f, '')
                    if val:
                        if not getattr(self, f'{f}_ru', ''):
                            setattr(self, f'{f}_ru', translate_text(val, 'ru') or '')
                        if not getattr(self, f'{f}_en', ''):
                            setattr(self, f'{f}_en', translate_text(val, 'en') or '')

            except Exception as e:
                print(f"Department translation failed: {e}")
        super().save(*args, **kwargs)


class DepartmentTask(BaseModel):
    """Bo'limning asosiy vazifalari"""
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='department_tasks', verbose_name="Bo'lim")
    title = models.CharField(max_length=255, default="", verbose_name="Vazifa sarlavhasi (ixtiyoriy)")
    title_ru = models.CharField(max_length=255, blank=True, default='', verbose_name="Sarlavha (RU)")
    title_en = models.CharField(max_length=255, blank=True, default='', verbose_name="Sarlavha (EN)")
    task_text = models.TextField(verbose_name="Vazifa matni")
    task_text_ru = models.TextField(blank=True, default='', verbose_name="Vazifa matni (RU)")
    task_text_en = models.TextField(blank=True, default='', verbose_name="Vazifa matni (EN)")
    order = models.IntegerField(default=0, verbose_name="Tartib raqami")

    class Meta:
        verbose_name = "Asosiy vazifa"
        verbose_name_plural = "Asosiy vazifalar"
        ordering = ['order', 'id']

    def __str__(self):
        return f"{self.department.name} - {self.title or self.task_text[:50]}"

    def save(self, *args, **kwargs):
        needs_translation = (
            (self.task_text and (not self.task_text_ru or not self.task_text_en)) or
            (self.title and (not self.title_ru or not self.title_en))
        )
        if needs_translation:
            try:
                import urllib.request
                import urllib.parse
                import json
                import re

                def strip_html(text):
                    return re.sub(r'<[^>]+>', ' ', text).strip()

                def translate(text, target):
                    plain = strip_html(text)
                    if not plain:
                        return ''
                    try:
                        url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=uz&tl={target}&dt=t&q=" + urllib.parse.quote(plain)
                        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                        res = urllib.request.urlopen(req, timeout=5)
                        data = json.loads(res.read())
                        return "".join([d[0] for d in data[0] if d[0]])
                    except Exception as e:
                        print("Direct translation error:", e)
                        return ''

                if self.title:
                    if not self.title_ru:
                        self.title_ru = translate(self.title, 'ru')
                    if not self.title_en:
                        self.title_en = translate(self.title, 'en')
                if self.task_text:
                    if not self.task_text_ru:
                        self.task_text_ru = translate(self.task_text, 'ru')
                    if not self.task_text_en:
                        self.task_text_en = translate(self.task_text, 'en')
            except Exception as e:
                print(f"DepartmentTask translation failed: {e}")

        super().save(*args, **kwargs)



class DepartmentPost(BaseModel):
    """Bo'limga tegishli qilingan ishlar / postlar"""
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='posts', verbose_name="Bo'lim")
    title = models.CharField(max_length=500, verbose_name="Sarlavha")
    title_ru = models.CharField(max_length=500, blank=True, default='', verbose_name="Sarlavha (RU)")
    title_en = models.CharField(max_length=500, blank=True, default='', verbose_name="Sarlavha (EN)")
    content = models.TextField(verbose_name="Matn")
    content_ru = models.TextField(blank=True, default='', verbose_name="Matn (RU)")
    content_en = models.TextField(blank=True, default='', verbose_name="Matn (EN)")
    image = models.ImageField(upload_to=generate_unique_filename, blank=True, null=True, verbose_name="Rasm (Asosiy)")
    image_url = models.URLField(blank=True, verbose_name="Rasm havolasi (Asosiy)")
    video = models.FileField(upload_to=generate_unique_filename, blank=True, null=True, verbose_name="Video (Asosiy)")
    video_url = models.URLField(blank=True, verbose_name="Video havolasi (Asosiy)")
    date = models.DateField(default=timezone.now, verbose_name="Sana")
    is_active = models.BooleanField(default=True, verbose_name="Faol")
    views_count = models.PositiveIntegerField(default=0, verbose_name="Ko'rishlar soni")

    class Meta:
        verbose_name = "Bo'lim amaliy ishi (loyihasi)"
        verbose_name_plural = "Bo'limlar: Amalga oshirilgan ishlar va loyihalar"
        ordering = ['-date', '-created_at']

    def __str__(self):
        return f"{self.department.name} - {self.title}"

    def save(self, *args, **kwargs):
        needs_translation = (
            (self.content and (not self.content_ru or not self.content_en)) or
            (self.title and (not self.title_ru or not self.title_en))
        )
        if needs_translation:
            try:
                import urllib.request
                import urllib.parse
                import json
                import re

                def strip_html(text):
                    if not text: return ""
                    return re.sub(r'<[^>]+>', ' ', text).strip()

                def translate_text(text, target):
                    plain = strip_html(text)
                    if not plain:
                        return ''
                    try:
                        url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=uz&tl={target}&dt=t&q=" + urllib.parse.quote(plain)
                        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                        res = urllib.request.urlopen(req, timeout=5)
                        data = json.loads(res.read())
                        return "".join([d[0] for d in data[0] if d[0]])
                    except Exception as e:
                        print("Direct translation error:", e)
                        return ''

                fields = ['title', 'content']
                for f in fields:
                    val = getattr(self, f, '')
                    if val:
                        if not getattr(self, f'{f}_ru', ''):
                            setattr(self, f'{f}_ru', translate_text(val, 'ru') or '')
                        if not getattr(self, f'{f}_en', ''):
                            setattr(self, f'{f}_en', translate_text(val, 'en') or '')
            except Exception as e:
                print(f"DepartmentPost translation failed: {e}")
        super().save(*args, **kwargs)

class DepartmentPostImage(BaseModel):
    """Bo'lim postlariga tegishli qo'shimcha rasmlar"""
    post = models.ForeignKey(DepartmentPost, on_delete=models.CASCADE, related_name='images', verbose_name="Post")
    image = models.ImageField(upload_to=generate_unique_filename, blank=True, null=True, verbose_name="Rasm (Qo'shimcha)")
    image_url = models.URLField(blank=True, verbose_name="Rasm havolasi (Qo'shimcha)")
    video = models.FileField(upload_to=generate_unique_filename, blank=True, null=True, verbose_name="Video (Qo'shimcha)")
    video_url = models.URLField(blank=True, verbose_name="Video havolasi (Qo'shimcha)")
    order = models.IntegerField(default=0, verbose_name="Tartib raqami")

    class Meta:
        verbose_name = "Post rasmi"
        verbose_name_plural = "Post rasmlari"
        ordering = ['order', 'id']

    def __str__(self):
        return f"{self.post.title} - Rasm {self.id}"

class DepartmentImage(BaseModel):
    """Bo'limga tegishli batafsil rasmlar"""
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='images', verbose_name="Bo'lim")
    image = models.ImageField(upload_to=generate_unique_filename, verbose_name="Rasm")
    order = models.IntegerField(default=0, verbose_name="Tartib raqami")

    class Meta:
        verbose_name = "Rasm"
        verbose_name_plural = "Rasmlar"
        ordering = ['order', 'id']

    def __str__(self):
        return f"{self.department.name} - Rasm {self.id}"


class DepartmentVideo(BaseModel):
    """Bo'limga tegishli batafsil videolar"""
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='videos', verbose_name="Bo'lim")
    video_url = models.URLField(verbose_name="Video havolasi")
    order = models.IntegerField(default=0, verbose_name="Tartib raqami")

    class Meta:
        verbose_name = "Video"
        verbose_name_plural = "Videolar"
        ordering = ['order', 'id']

    def __str__(self):
        return f"{self.department.name} - Video {self.id}"


class Pedagogue(BaseModel):
    """Malaka oshirgan pedagoglar"""
    full_name = models.CharField(max_length=200, verbose_name="F.I.Sh")
    full_name_ru = models.CharField(max_length=200, blank=True, default='', verbose_name="F.I.Sh (RU)")
    full_name_en = models.CharField(max_length=200, blank=True, default='', verbose_name="F.I.Sh (EN)")
    
    bio = models.TextField(blank=True, verbose_name="Biografiya / Qisqacha ma'lumot")
    bio_ru = models.TextField(blank=True, default='', verbose_name="Biografiya (RU)")
    bio_en = models.TextField(blank=True, default='', verbose_name="Biografiya (EN)")
    
    image = models.ImageField(upload_to=generate_unique_filename, blank=True, null=True, verbose_name="Rasm")
    order = models.IntegerField(default=0, verbose_name="Tartib raqami")

    class Meta:
        verbose_name = "Pedagog"
        verbose_name_plural = "Pedagoglar"
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.full_name

    def save(self, *args, **kwargs):
        if not getattr(self, 'full_name_ru', '') or not getattr(self, 'full_name_en', '') or \
           not getattr(self, 'bio_ru', '') or not getattr(self, 'bio_en', ''):
            try:
                import urllib.request
                import urllib.parse
                import json
                import re

                def strip_html(text):
                    if not text: return ""
                    return re.sub(r'<[^>]+>', ' ', text).strip()

                def translate_text(text, target):
                    plain = strip_html(text)
                    if not plain:
                        return ''
                    try:
                        url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=uz&tl={target}&dt=t&q=" + urllib.parse.quote(plain)
                        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                        res = urllib.request.urlopen(req, timeout=5)
                        data = json.loads(res.read())
                        return "".join([d[0] for d in data[0] if d[0]])
                    except Exception as e:
                        print("Direct translation error:", e)
                        return ''

                fields = ['full_name', 'bio']
                for f in fields:
                    val = getattr(self, f, '')
                    if val:
                        if not getattr(self, f'{f}_ru', ''):
                            setattr(self, f'{f}_ru', translate_text(val, 'ru') or '')
                        if not getattr(self, f'{f}_en', ''):
                            setattr(self, f'{f}_en', translate_text(val, 'en') or '')

            except Exception as e:
                print(f"Pedagogue translation failed: {e}")
        super().save(*args, **kwargs)


class PedagogueProject(BaseModel):
    """Pedagog loyihalari / Ijodiy ishlar"""
    pedagogue = models.ForeignKey(Pedagogue, on_delete=models.CASCADE, related_name='projects', verbose_name="Pedagog")
    title = models.CharField(max_length=300, verbose_name="Loyiha nomi")
    title_ru = models.CharField(max_length=300, blank=True, default='', verbose_name="Loyiha nomi (RU)")
    title_en = models.CharField(max_length=300, blank=True, default='', verbose_name="Loyiha nomi (EN)")
    
    description = models.TextField(blank=True, default='', verbose_name="Loyiha tavsifi")
    description_ru = models.TextField(blank=True, default='', verbose_name="Loyiha tavsifi (RU)")
    description_en = models.TextField(blank=True, default='', verbose_name="Loyiha tavsifi (EN)")
    
    views_count = models.PositiveIntegerField(default=0, verbose_name="Ko'rishlar soni")
    votes_count = models.PositiveIntegerField(default=0, verbose_name="Ovozlar soni (Like)")

    class Meta:
        verbose_name = "Pedagog loyihasi"
        verbose_name_plural = "Pedagog loyihalari"
        ordering = ['-votes_count', '-created_at']

    def __str__(self):
        return f"{self.title} - {self.pedagogue.full_name}"

    def save(self, *args, **kwargs):
        if not getattr(self, 'title_ru', '') or not getattr(self, 'title_en', ''):
            try:
                import urllib.request
                import urllib.parse
                import json
                import re

                def strip_html(text):
                    if not text: return ""
                    return re.sub(r'<[^>]+>', ' ', text).strip()

                def translate_text(text, target):
                    plain = strip_html(text)
                    if not plain:
                        return ''
                    try:
                        url = f"https://translate.googleapis.com/translate_a/single?client=gtx&sl=uz&tl={target}&dt=t&q=" + urllib.parse.quote(plain)
                        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                        res = urllib.request.urlopen(req, timeout=5)
                        data = json.loads(res.read())
                        return "".join([d[0] for d in data[0] if d[0]])
                    except Exception as e:
                        print("Direct translation error:", e)
                        return ''

                fields = []
                for f in fields:
                    val = getattr(self, f, '')
                    if val:
                        if not getattr(self, f'{f}_ru', ''):
                            setattr(self, f'{f}_ru', translate_text(val, 'ru') or '')
                        if not getattr(self, f'{f}_en', ''):
                            setattr(self, f'{f}_en', translate_text(val, 'en') or '')
            except Exception as e:
                print(f"PedagogueProject translation failed: {e}")
        super().save(*args, **kwargs)


class PedagogueProjectImage(BaseModel):
    """Pedagog loyihasi rasmlari"""
    project = models.ForeignKey(PedagogueProject, on_delete=models.CASCADE, related_name='images', verbose_name="Loyiha")
    image = models.ImageField(upload_to=generate_unique_filename, verbose_name="Rasm")
    
    class Meta:
        verbose_name = "Loyiha rasmi"
        verbose_name_plural = "Loyiha rasmlari"
        ordering = ['created_at']

    def __str__(self):
        return f"Rasm: {self.project.title}"


class AntiCorruptionContent(BaseModel):
    """Korrupsiyaga qarshi kurash sahifasi asosiy matnlari va aloqa kanallari"""
    title = models.CharField(max_length=300, default="Korrupsiyaga qarshi kurash", verbose_name="Asosiy sarlavha")
    title_ru = models.CharField(max_length=300, blank=True, default="Противодействие коррупции", verbose_name="Asosiy sarlavha (RU)")
    title_en = models.CharField(max_length=300, blank=True, default="Anti-Corruption Compliance", verbose_name="Asosiy sarlavha (EN)")

    intro_text = models.TextField(verbose_name="Kirish matni / Siyosat bayoni")
    intro_text_ru = models.TextField(blank=True, default='', verbose_name="Kirish matni (RU)")
    intro_text_en = models.TextField(blank=True, default='', verbose_name="Kirish matni (EN)")

    policy_goals = models.TextField(blank=True, default='', verbose_name="Asosiy maqsad va vazifalar")
    policy_goals_ru = models.TextField(blank=True, default='', verbose_name="Asosiy maqsad va vazifalar (RU)")
    policy_goals_en = models.TextField(blank=True, default='', verbose_name="Asosiy maqsad va vazifalar (EN)")

    hotline_phone = models.CharField(max_length=100, default="+998 77 363 38 36", verbose_name="Ishonch telefoni (Hotline)")
    agency_hotline = models.CharField(max_length=100, default="1253", verbose_name="Korrupsiyaga qarshi kurashish agentligi Call-markazi")
    telegram_bot = models.CharField(max_length=200, blank=True, default="https://t.me/uzbamalakamakebot", verbose_name="Telegram bot / kanal")
    email = models.EmailField(blank=True, default="uzbahuzuridagimarkaz@gmail.com", verbose_name="Murojaat uchun elektron pochta")

    officer_name = models.CharField(max_length=200, blank=True, default="Komplayens nazorati mas'ul xodimi", verbose_name="Mas'ul shaxs F.I.Sh")
    officer_name_ru = models.CharField(max_length=200, blank=True, default="", verbose_name="Mas'ul shaxs (RU)")
    officer_name_en = models.CharField(max_length=200, blank=True, default="", verbose_name="Mas'ul shaxs (EN)")
    officer_position = models.CharField(max_length=300, blank=True, default="Korrupsiyaga qarshi ichki nazorat (komplayens-nazorat) tuzilmasi mas'uli", verbose_name="Lavozimi")
    officer_position_ru = models.CharField(max_length=300, blank=True, default="", verbose_name="Lavozimi (RU)")
    officer_position_en = models.CharField(max_length=300, blank=True, default="", verbose_name="Lavozimi (EN)")
    officer_phone = models.CharField(max_length=100, blank=True, default="+998 77 363 38 36", verbose_name="Mas'ul shaxs telefoni")
    officer_photo = models.ImageField(upload_to=generate_unique_filename, blank=True, null=True, verbose_name="Mas'ul shaxs rasmi")
    reception_hours = models.CharField(max_length=200, blank=True, default="Dushanba - Juma: 09:00 - 17:00", verbose_name="Qabul vaqti")

    class Meta:
        verbose_name = "Korrupsiyaga qarshi kurash: Asosiy ma'lumot va aloqa"
        verbose_name_plural = "Korrupsiyaga qarshi kurash: Asosiy ma'lumot va aloqa"

    def __str__(self):
        return self.title

    @classmethod
    def get_instance(cls):
        instance = cls.objects.first()
        if not instance:
            instance = cls.objects.create(
                title="Korrupsiyaga qarshi kurash",
                intro_text="O'zbekiston Badiiy akademiyasi huzuridagi Markazda korrupsiyaviy holatlarning har qanday ko'rinishiga nisbatan murosasiz munosabatni shakllantirish, ta'lim va qayta tayyorlash jarayonlarining ochiqligi hamda shaffofligini ta'minlash ustuvor vazifa hisoblanadi.",
                policy_goals="• Markaz xodimlari va tinglovchilari o'rtasida korrupsiyaga qarshi huquqiy madaniyatni yuksaltirish;\n• Malaka oshirish va attestatsiya jarayonlarida inson omilini kamaytirish va raqamlashtirish;\n• Manfaatlar to'qnashuvi va korrupsiyaviy xavf-xatarlarni o'z vaqtida aniqlash hamda bartaraf etish;\n• Korrupsiya holatlari haqida xabar berish mexanizmlarining ochiqligi va murojaat qiluvchilarning huquqiy himoyasini ta'minlash."
            )
        return instance


class AntiCorruptionDocument(BaseModel):
    CATEGORY_CHOICES = [
        ('law', 'Qonunchilik hujjatlari (Qonunlar, Farmonlar)'),
        ('internal', 'Ichki idoraviy hujjatlar va nizomlar'),
        ('report', 'Hisobotlar va monitoring natijalari'),
        ('memo', 'Eslatmalar va profilaktik materiallar'),
    ]

    title = models.CharField(max_length=500, verbose_name="Hujjat nomi")
    title_ru = models.CharField(max_length=500, blank=True, default='', verbose_name="Hujjat nomi (RU)")
    title_en = models.CharField(max_length=500, blank=True, default='', verbose_name="Hujjat nomi (EN)")
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='internal', verbose_name="Hujjat toifasi")
    document_number = models.CharField(max_length=100, blank=True, default='', verbose_name="Hujjat raqami")
    date = models.DateField(default=timezone.now, verbose_name="Qabul qilingan sana")
    file = models.FileField(upload_to=generate_unique_filename, blank=True, null=True, verbose_name="Fayl (PDF/Word)")
    external_url = models.URLField(blank=True, default='', verbose_name="Tashqi havola (lex.uz va h.k.)")
    description = models.TextField(blank=True, default='', verbose_name="Qisqacha tavsif")
    description_ru = models.TextField(blank=True, default='', verbose_name="Qisqacha tavsif (RU)")
    description_en = models.TextField(blank=True, default='', verbose_name="Qisqacha tavsif (EN)")
    content = models.TextField(blank=True, default='', verbose_name="Hujjat to'liq matni (ichki nizomlar uchun)")
    content_ru = models.TextField(blank=True, default='', verbose_name="Hujjat to'liq matni (RU)")
    content_en = models.TextField(blank=True, default='', verbose_name="Hujjat to'liq matni (EN)")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib raqami")
    is_active = models.BooleanField(default=True, verbose_name="Faol")

    class Meta:
        verbose_name = "Korrupsiyaga qarshi kurash hujjati"
        verbose_name_plural = "Korrupsiyaga qarshi kurash: Hujjatlar va hisobotlar"
        ordering = ['order', '-date', '-created_at']

    def __str__(self):
        return self.title


class AntiCorruptionPost(BaseModel):
    """Korrupsiyaga qarshi kurash tadbirlari, amaliy ishlar va targ'ibot postlari"""
    title = models.CharField(max_length=500, verbose_name="Mavzu / Sarlavha")
    title_ru = models.CharField(max_length=500, blank=True, default='', verbose_name="Mavzu (RU)")
    title_en = models.CharField(max_length=500, blank=True, default='', verbose_name="Mavzu (EN)")
    content = models.TextField(verbose_name="Batafsil matn / Hisobot")
    content_ru = models.TextField(blank=True, default='', verbose_name="Batafsil matn (RU)")
    content_en = models.TextField(blank=True, default='', verbose_name="Batafsil matn (EN)")
    date = models.DateField(default=timezone.now, verbose_name="O'tkazilgan sana")
    image = models.ImageField(upload_to=generate_unique_filename, blank=True, null=True, verbose_name="Asosiy rasm")
    views_count = models.PositiveIntegerField(default=0, verbose_name="Ko'rishlar soni")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib raqami")
    is_active = models.BooleanField(default=True, verbose_name="Faol")

    class Meta:
        verbose_name = "Korrupsiyaga qarshi kurash posti"
        verbose_name_plural = "Korrupsiyaga qarshi kurash: Tadbirlar va postlar"
        ordering = ['order', '-date', '-created_at']

    def __str__(self):
        return self.title


class AntiCorruptionPostImage(BaseModel):
    """Postning qo'shimcha fotogalereyasi"""
    post = models.ForeignKey(AntiCorruptionPost, on_delete=models.CASCADE, related_name='images', verbose_name="Post")
    image = models.ImageField(upload_to=generate_unique_filename, verbose_name="Rasm")
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib raqami")

    class Meta:
        verbose_name = "Post rasmi"
        verbose_name_plural = "Post rasmlari"
        ordering = ['order', 'created_at']

    def __str__(self):
        return f"{self.post.title} - Rasm #{self.id}"


class Survey(BaseModel):
    """Tinglovchilar uchun so'rovnoma (Anonim yoki Ochiq) modeli"""
    STATUS_CHOICES = [
        ('draft', 'Qoralama'),
        ('active', 'Faol (Saytda ko‘rinadi)'),
        ('closed', 'Yakunlangan / Yopilgan'),
        ('archived', 'Arxiv'),
    ]

    title = models.CharField(
        max_length=500,
        default="Tinglovchilar uchun so‘rovnoma",
        verbose_name="So‘rovnoma nomi"
    )
    title_ru = models.CharField(max_length=500, blank=True, default='', verbose_name="So‘rovnoma nomi (RU)")
    title_en = models.CharField(max_length=500, blank=True, default='', verbose_name="So‘rovnoma nomi (EN)")

    description = models.TextField(
        blank=True,
        default=(
            "Hurmatli tinglovchi!\n\n"
            "O‘zbekiston Badiiy akademiyasi huzuridagi Badiiy ta’lim yo‘nalishlarida pedagog va mutaxassis "
            "kadrlarni qayta tayyorlash hamda ularning malakasini oshirish markazida ta’lim jarayonini "
            "takomillashtirish, har tomonlama qulay shart-sharoitlar yaratish uchun Sizning fikringiz juda "
            "ham muhimdir. Shu bois so‘rovnoma anketasi savollariga javob berishingizni so‘raymiz!"
        ),
        verbose_name="Kirish va tushuntirish matni"
    )
    description_ru = models.TextField(blank=True, default='', verbose_name="Kirish matni (RU)")
    description_en = models.TextField(blank=True, default='', verbose_name="Kirish matni (EN)")

    thanks_message = models.TextField(
        blank=True,
        default=(
            "Fikr va mulohazalaringiz uchun tashakkur!\n"
            "Sizning takliflaringiz soha rivojiga hissa qo‘shishiga ishonamiz!"
        ),
        verbose_name="Minnatdorchilik xabari"
    )
    thanks_message_ru = models.TextField(blank=True, default='', verbose_name="Minnatdorchilik xabari (RU)")
    thanks_message_en = models.TextField(blank=True, default='', verbose_name="Minnatdorchilik xabari (EN)")

    is_anonymous = models.BooleanField(
        default=True,
        verbose_name="Anonim so‘rovnoma",
        help_text="Belgilansa, tinglovchining shaxsiy ma'lumotlari (F.I.Sh., telefon, IP) so'ralmaydi va saqlanmaydi."
    )
    allow_multiple = models.BooleanField(
        default=False,
        verbose_name="Qayta topshirishga ruxsat berish",
        help_text="Belgilansa, bitta foydalanuvchi bir necha marta javob yuborishi mumkin."
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='active',
        verbose_name="Holati"
    )
    start_date = models.DateTimeField(blank=True, null=True, verbose_name="Boshlanish vaqti (ixtiyoriy)")
    end_date = models.DateTimeField(blank=True, null=True, verbose_name="Tugash vaqti (ixtiyoriy)")

    word_file = models.FileField(
        upload_to=generate_unique_filename,
        blank=True,
        null=True,
        verbose_name="Savollar Word fayli (.docx yoki .doc)",
        help_text="Word fayl yuklab saqlasangiz, ichidagi savollar va javob variantlari avtomatik ravishda bazaga qo'shiladi."
    )
    replace_questions_on_upload = models.BooleanField(
        default=True,
        verbose_name="Word fayl yuklanganda savollarni yangilash",
        help_text="Belgilansa, yangi Word fayl yuklanganda eski savollar o'rniga yangi fayldagi savollar yoziladi."
    )
    order = models.PositiveIntegerField(default=0, verbose_name="Tartib raqami")
    is_active = models.BooleanField(default=True, verbose_name="Faol")

    class Meta:
        verbose_name = "So‘rovnoma"
        verbose_name_plural = "So‘rovnomalar (Tinglovchilar uchun)"
        ordering = ['order', '-created_at']

    def __str__(self):
        mode = "Anonim" if self.is_anonymous else "Ochiq"
        return f"{self.title} ({mode})"


class SurveyQuestion(BaseModel):
    """So'rovnoma savoli modeli"""
    QUESTION_TYPES = [
        ('single', 'Bitta javobli (Variant tanlash)'),
        ('multiple', 'Bir nechta javobli (Checkbox)'),
        ('yes_no', 'Ha / Yo‘q'),
        ('rating', 'Baholash shkalasi (1–5 ball)'),
        ('likert', 'Likert shkalasi (1–5 daraja)'),
        ('text', 'Ochiq matn (Erkin javob yozish)'),
    ]

    survey = models.ForeignKey(
        Survey,
        on_delete=models.CASCADE,
        related_name='questions',
        verbose_name="So‘rovnoma"
    )
    order = models.PositiveIntegerField(default=1, verbose_name="Savol №")
    question_text = models.TextField(verbose_name="Savol matni (UZ)")
    question_text_ru = models.TextField(blank=True, default='', verbose_name="Savol matni (RU)")
    question_text_en = models.TextField(blank=True, default='', verbose_name="Savol matni (EN)")

    question_type = models.CharField(
        max_length=20,
        choices=QUESTION_TYPES,
        default='single',
        verbose_name="Savol turi"
    )
    is_required = models.BooleanField(default=True, verbose_name="Majburiy")

    options_json = models.JSONField(
        default=list,
        blank=True,
        verbose_name="Javob variantlari (UZ)",
        help_text="Har bir variant ro'yxat elementi sifatida saqlanadi."
    )
    options_ru_json = models.JSONField(default=list, blank=True, verbose_name="Javob variantlari (RU)")
    options_en_json = models.JSONField(default=list, blank=True, verbose_name="Javob variantlari (EN)")

    has_detail_input = models.BooleanField(
        default=False,
        verbose_name="Qo‘shimcha izoh maydoni bormi?"
    )
    detail_trigger = models.CharField(
        max_length=255,
        blank=True,
        default='',
        verbose_name="Izoh chiqadigan variant (masalan: Boshqa)",
        help_text="Shu variant tanlanganda qo'shimcha matn kiritish maydoni ochiladi."
    )
    detail_label = models.CharField(
        max_length=300,
        blank=True,
        default='',
        verbose_name="Yordamchi izoh matni (Placeholder / Hint)"
    )
    detail_label_ru = models.CharField(max_length=300, blank=True, default='', verbose_name="Yordamchi izoh (RU)")
    detail_label_en = models.CharField(max_length=300, blank=True, default='', verbose_name="Yordamchi izoh (EN)")

    class Meta:
        verbose_name = "So‘rovnoma savoli"
        verbose_name_plural = "So‘rovnoma savollari"
        ordering = ['order', 'id']

    def __str__(self):
        return f"{self.order}. {self.question_text[:70]}"


class SurveyResponse(BaseModel):
    """Topshirilgan so'rovnoma javoblari to'plami (Anonim rejimda shaxsiy ma'lumot saqlanmaydi)"""
    survey = models.ForeignKey(
        Survey,
        on_delete=models.CASCADE,
        related_name='responses',
        verbose_name="So‘rovnoma"
    )
    respondent_name = models.CharField(
        max_length=255,
        blank=True,
        default='',
        verbose_name="Respondent F.I.Sh. (faqat ochiq so'rovnomada)"
    )
    course_name = models.CharField(
        max_length=255,
        blank=True,
        default='',
        verbose_name="O‘quv kursi / Yo‘nalish (ixtiyoriy)"
    )

    class Meta:
        verbose_name = "So‘rovnoma javobi"
        verbose_name_plural = "So‘rovnoma natijalari (Javoblar)"
        ordering = ['-created_at']

    def __str__(self):
        who = "Anonim" if (self.survey.is_anonymous or not self.respondent_name) else self.respondent_name
        return f"Javob #{self.id} — {self.survey.title} ({who})"


class SurveyAnswer(BaseModel):
    """Har bir savolga berilgan javob"""
    response = models.ForeignKey(
        SurveyResponse,
        on_delete=models.CASCADE,
        related_name='answers',
        verbose_name="Javob varaqasi"
    )
    question = models.ForeignKey(
        SurveyQuestion,
        on_delete=models.CASCADE,
        related_name='answers',
        verbose_name="Savol"
    )
    selected_options = models.JSONField(default=list, blank=True, verbose_name="Tanlangan variant(lar)")
    text_answer = models.TextField(blank=True, default='', verbose_name="Ochiq javob / Izoh")
    rating_value = models.IntegerField(blank=True, null=True, verbose_name="Baho")

    class Meta:
        verbose_name = "Savol javobi"
        verbose_name_plural = "Savollar javoblari"
        ordering = ['question__order', 'id']

    def __str__(self):
        return f"Q{self.question.order}: {', '.join(self.selected_options) or self.text_answer[:50]}"


class SurveyParticipation(BaseModel):
    """
    Bir martalik qatnashish nazorati uchun alohida jadval.
    Anonim javoblar (SurveyResponse) bilan bevosita bog'lanmaydi (TZ 8-band talabi).
    """
    survey = models.ForeignKey(
        Survey,
        on_delete=models.CASCADE,
        related_name='participations',
        verbose_name="So‘rovnoma"
    )
    token_hash = models.CharField(max_length=64, db_index=True, verbose_name="Token xeshi (SHA-256)")

    class Meta:
        verbose_name = "Qatnashish belgisi"
        verbose_name_plural = "Qatnashish nazorati"
        unique_together = [('survey', 'token_hash')]



