"""
DRF Views for the Educational Center Management System.
Cleaned up version with simplified models and improved functionality.
"""
try:
    import pandas as pd
except ImportError:  # pragma: no cover - optional in lightweight setups
    pd = None
from io import BytesIO
import logging
import os
from django.db import transaction
from django.http import JsonResponse
from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action, api_view, permission_classes, throttle_classes, authentication_classes
from rest_framework.throttling import AnonRateThrottle
from django.db.models import Q
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from rest_framework_simplejwt.views import TokenObtainPairView

from django.core.cache import caches
from .client_ip import get_client_ip
from .uzbek_alphabet import to_new_uzbek_alphabet
from .training_plan_utils import (
    MONTH_CHOICES,
    normalize_direction,
    normalize_region,
)

from .models import (
    News, NewsImage, NewsCategory, GalleryItem, GalleryImage, ArtGalleryItem, Appeal, Application, Listener, TrainingPlanRecord, Teacher, Personnel,
    Course, JournalIssue, Document, Statistics, YearlyStatistics,
    AppContent, AppHeroImage, JournalSettings, InternationalSettings, InternationalPartner,
    InternationalProject, InternationalProjectImage, InternationalMedia,
    AntiCorruptionContent, AntiCorruptionDocument, AntiCorruptionPost, AntiCorruptionPostImage
)
from .serializers import (
    NewsSerializer, NewsCreateSerializer, NewsImageSerializer, NewsCategorySerializer,
    GalleryItemSerializer, ArtGalleryItemSerializer, AppealSerializer, ApplicationSerializer, ApplicationTrackSerializer, ListenerSerializer, PublicCertificateVerifySerializer, ListenerBulkImportSerializer,
    TrainingPlanRecordSerializer,
    TeacherSerializer, PersonnelSerializer, CourseSerializer,
    JournalIssueSerializer, DocumentSerializer, StatisticsSerializer,
    YearlyStatisticsSerializer, AppContentSerializer, JournalSettingsSerializer,
    InternationalSettingsSerializer, InternationalPartnerSerializer,
    InternationalProjectSerializer, InternationalProjectImageSerializer, InternationalMediaSerializer,
    AntiCorruptionContentSerializer, AntiCorruptionDocumentSerializer, AntiCorruptionPostSerializer
)

logger = logging.getLogger('core')


def is_static_admin_request(request):
    from django.conf import settings
    if not settings.DEBUG and not getattr(settings, 'ALLOW_STATIC_ADMIN_AUTH', False):
        return False
    if not settings.STATIC_ADMIN_TOKEN or settings.STATIC_ADMIN_TOKEN == 'static-admin-token':
        return False
    auth_header = request.headers.get('Authorization', '')
    expected = f"Bearer {settings.STATIC_ADMIN_TOKEN}"
    return auth_header == expected


def has_admin_access(request, model=None):
    if is_static_admin_request(request):
        return True
    user = getattr(request, 'user', None)
    if not user or not getattr(user, 'is_authenticated', False) or not getattr(user, 'is_active', False) or not getattr(user, 'is_staff', False):
        return False
    if model is not None and not getattr(user, 'is_superuser', False):
        return bool(hasattr(user, 'has_perm') and user.has_perm(f'{model._meta.app_label}.view_{model._meta.model_name}'))
    return True


def has_model_access(request, view):
    user = getattr(request, 'user', None)
    if not user or not user.is_authenticated or not user.is_active or not user.is_staff:
        return False
    if getattr(user, 'is_superuser', False):
        return True
    queryset = getattr(view, 'queryset', None)
    model = getattr(queryset, 'model', None)
    if model is None:
        serializer = getattr(view, 'serializer_class', None)
        model = getattr(getattr(serializer, 'Meta', None), 'model', None)
    if model is None:
        model = {
            'StatisticsViewSet': Statistics, 'AppContentViewSet': AppContent,
            'JournalSettingsViewSet': JournalSettings,
            'InternationalSettingsViewSet': InternationalSettings,
            'AntiCorruptionContentViewSet': AntiCorruptionContent,
        }.get(type(view).__name__)
    if model is None:
        return False
    action_name = getattr(view, 'action', None)
    if action_name == 'bulk_import':
        return all(getattr(user, 'has_perm', lambda permission: False)(
            f'{model._meta.app_label}.{operation}_{model._meta.model_name}')
            for operation in ('add', 'change'))
    operation = {'GET': 'view', 'HEAD': 'view', 'OPTIONS': 'view',
                 'POST': 'add', 'PUT': 'change', 'PATCH': 'change', 'DELETE': 'delete'}.get(request.method)
    if action_name in ('add_images', 'toggle_active', 'toggle_important') and request.method == 'POST':
        operation = 'change'
    if model in (Statistics, AppContent, JournalSettings, InternationalSettings, AntiCorruptionContent) and request.method == 'POST':
        operation = 'change'
    return bool(operation and hasattr(user, 'has_perm') and user.has_perm(f'{model._meta.app_label}.{operation}_{model._meta.model_name}'))


class IsAdminOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.method in permissions.SAFE_METHODS or has_model_access(request, view)


class IsAdminOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        return has_model_access(request, view)


from .models import Department, DepartmentPost, Pedagogue, PedagogueProject
from .serializers import DepartmentSerializer, PedagogueSerializer, PedagogueProjectSerializer
from rest_framework.decorators import action

class DepartmentViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Department.objects.all().order_by('order', '-created_at')
    serializer_class = DepartmentSerializer
    permission_classes = [permissions.AllowAny]

class PedagogueViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Pedagogue.objects.all().order_by('order', '-created_at')
    serializer_class = PedagogueSerializer
    permission_classes = [permissions.AllowAny]

class PedagogueProjectViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = PedagogueProject.objects.all().order_by('-votes_count', '-created_at')
    serializer_class = PedagogueProjectSerializer
    permission_classes = [permissions.AllowAny]
    authentication_classes = []

    @action(detail=True, methods=['post'], authentication_classes=[], permission_classes=[permissions.AllowAny])
    def view(self, request, pk=None):
        from django.core.cache import cache
        project = self.get_object()
        ip = get_client_ip(request)
        cache_key = f"view_proj_lock_{project.pk}_{ip}"
        if not cache.get(cache_key):
            project.views_count += 1
            project.save(update_fields=['views_count'])
            cache.set(cache_key, True, timeout=300)
        return Response({'views_count': project.views_count})

    @action(detail=True, methods=['post'], authentication_classes=[], permission_classes=[permissions.AllowAny])
    def vote(self, request, pk=None):
        from django.core.cache import cache
        project = self.get_object()
        ip = get_client_ip(request)
        cache_key = f"vote_lock_{project.pk}_{ip}"
        if cache.get(cache_key):
            return Response(
                {'detail': "Siz ushbu loyihaga allaqachon ovoz bergansiz. Har bir foydalanuvchi sutkasiga 1 marta ovoz berishi mumkin."},
                status=status.HTTP_429_TOO_MANY_REQUESTS
            )
        project.votes_count += 1
        project.save(update_fields=['votes_count'])
        cache.set(cache_key, True, timeout=86400)
        return Response({'votes_count': project.votes_count})

class NewsViewSet(viewsets.ModelViewSet):
    """ViewSet for News CRUD operations with inline images."""
    queryset = News.objects.all().order_by('-created_at')
    serializer_class = NewsSerializer
    permission_classes = [IsAdminOrReadOnly]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_queryset(self):
        if has_admin_access(self.request):
            queryset = News.objects.all().order_by('-created_at')
        else:
            queryset = News.objects.filter(is_active=True).order_by('-created_at')
        
        important_only = self.request.query_params.get('important', None)
        if important_only == 'true':
            queryset = queryset.filter(is_important=True)

        show_all = self.request.query_params.get('all', None)
        if show_all != 'true' and not has_admin_access(self.request):
            queryset = queryset.filter(is_active=True)
        
        return queryset

    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return NewsCreateSerializer
        return NewsSerializer

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['lang'] = self.request.query_params.get('lang', 'uz')
        return context

    def perform_create(self, serializer):
        serializer.save(is_active=True)

    def create(self, request, *args, **kwargs):
        """Create news with optional images."""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        news = serializer.save(is_active=True)

        # Handle multiple image upload
        images = request.FILES.getlist('images')
        raw_orders = request.data.getlist('image_orders')
        parsed_orders = []
        for idx, value in enumerate(raw_orders):
            try:
                parsed_orders.append(int(value))
            except (TypeError, ValueError):
                parsed_orders.append(idx)

        for idx, img in enumerate(images):
            image_order = parsed_orders[idx] if idx < len(parsed_orders) else idx
            NewsImage.objects.create(news=news, image=img, order=image_order)

        # Return full serialized response
        response_serializer = NewsSerializer(news, context={'request': request})
        return Response(response_serializer.data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=['post'], parser_classes=[MultiPartParser])
    def add_images(self, request, pk=None):
        """Add images to existing news."""
        news = self.get_object()
        images = request.FILES.getlist('images')
        last_order = news.images.count()

        for idx, img in enumerate(images):
            NewsImage.objects.create(news=news, image=img, order=last_order + idx)

        serializer = NewsSerializer(news, context={'request': request})
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def toggle_active(self, request, pk=None):
        """Toggle the is_active status of a news item."""
        news = self.get_object()
        news.is_active = not news.is_active
        news.save()
        serializer = NewsSerializer(news, context={'request': request})
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def toggle_important(self, request, pk=None):
        """Toggle the is_important status of a news item."""
        news = self.get_object()
        news.is_important = not news.is_important
        news.save()
        serializer = NewsSerializer(news, context={'request': request})
        return Response(serializer.data)


class NewsCategoryViewSet(viewsets.ModelViewSet):
    queryset = NewsCategory.objects.filter(is_active=True).order_by('order', 'name')
    serializer_class = NewsCategorySerializer
    permission_classes = [IsAdminOrReadOnly]

    def get_queryset(self):
        if has_admin_access(self.request, NewsCategory):
            return NewsCategory.objects.all().order_by('order', 'name')
        return NewsCategory.objects.filter(is_active=True).order_by('order', 'name')

    def perform_create(self, serializer):
        serializer.save(is_active=True)


class GalleryItemViewSet(viewsets.ModelViewSet):
    """ViewSet for Gallery CRUD operations - simple images only."""
    queryset = GalleryItem.objects.filter(is_active=True).order_by('order', '-created_at')
    serializer_class = GalleryItemSerializer
    permission_classes = [IsAdminOrReadOnly]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_queryset(self):
        queryset = GalleryItem.objects.all().order_by('order', '-created_at')
        if has_admin_access(self.request):
            return queryset
        return queryset.filter(is_active=True)

    def create(self, request, *args, **kwargs):
        title = request.data.get('title', '')
        order = request.data.get('order', 0)
        cover_image = request.FILES.get('cover_image')
        images = request.FILES.getlist('images')

        if not cover_image and images:
            cover_image = images[0]

        if not cover_image:
            return Response({'detail': 'Muqova rasmi yoki kamida bitta rasm kerak.'}, status=status.HTTP_400_BAD_REQUEST)

        item = GalleryItem.objects.create(
            title=title,
            cover_image=cover_image,
            order=order or 0,
            is_active=True,
        )

        raw_orders = request.data.getlist('image_orders')
        parsed_orders = []
        for idx, value in enumerate(raw_orders):
            try:
                parsed_orders.append(int(value))
            except (TypeError, ValueError):
                parsed_orders.append(idx)

        upload_images = images if images else [cover_image]
        for idx, image in enumerate(upload_images):
            GalleryImage.objects.create(
                gallery=item,
                image=image,
                order=parsed_orders[idx] if idx < len(parsed_orders) else idx,
            )

        serializer = GalleryItemSerializer(item, context={'request': request})
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=['post'], parser_classes=[MultiPartParser])
    def bulk_upload(self, request):
        """Upload multiple images at once."""
        images = request.FILES.getlist('images')
        last_order = GalleryItem.objects.count()
        created = []

        for idx, img in enumerate(images):
            item = GalleryItem.objects.create(cover_image=img, order=last_order + idx)
            created.append(item)

        serializer = GalleryItemSerializer(created, many=True, context={'request': request})
        return Response({
            'success': True,
            'message': f"{len(created)} ta rasm qo'shildi",
            'items': serializer.data
        }, status=status.HTTP_201_CREATED)


class CertificateSearchThrottle(AnonRateThrottle):
    scope = 'certificate_search'


class ListenerViewSet(viewsets.ModelViewSet):
    """ViewSet for Listener CRUD operations with MO/QT types."""
    queryset = Listener.objects.all()
    serializer_class = ListenerSerializer
    permission_classes = [IsAdminOnly]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_permissions(self):
        if self.action == 'search':
            return [permissions.AllowAny()]
        return [permission() for permission in self.permission_classes]

    def get_queryset(self):
        queryset = Listener.objects.all()
        record_type = self.request.query_params.get('record_type', None)
        if record_type in ['MO', 'QT']:
            queryset = queryset.filter(record_type=record_type)

        search = self.request.query_params.get('search', None)
        if search:
            from django.db.models import Q
            queryset = queryset.filter(
                Q(full_name__icontains=search) |
                Q(record_type__icontains=search) |
                Q(number__icontains=search) |
                Q(workplace__icontains=search) |
                Q(series__icontains=search) |
                Q(course_type__icontains=search) |
                Q(duration__icontains=search)
            )
        return queryset

    def create(self, request, *args, **kwargs):
        payload = request.data.copy()
        record_type = (payload.get('record_type') or 'MO').upper()
        payload['record_type'] = record_type
        payload['series'] = payload.get('series') or record_type
        serializer = self.get_serializer(data=payload)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)

    @action(
        detail=False,
        methods=['get'],
        permission_classes=[permissions.AllowAny],
        throttle_classes=[CertificateSearchThrottle],
    )
    def search(self, request):
        """Verify only a complete certificate identifier; never return a list or internal fields."""
        import re
        series = request.query_params.get('series', '').upper().strip()
        number = request.query_params.get('number', '').strip()
        if series not in ('MO', 'QT') or not re.fullmatch(r'\d{4,20}', number):
            resp = Response({"detail": "Sertifikat turi va toliq raqamini kiriting."}, status=400)
            resp['Cache-Control'] = 'no-store'
            return resp
        listener = Listener.objects.filter(record_type=series, number=number).first()
        if not listener:
            resp = Response({'found': False})
            resp['Cache-Control'] = 'no-store'
            return resp
        resp = Response({
            'found': True,
            'data': PublicCertificateVerifySerializer(listener, context={'request': request}).data,
        })
        resp['Cache-Control'] = 'no-store'
        return resp

    @action(detail=False, methods=['post'], parser_classes=[MultiPartParser])
    def bulk_import(self, request):
        """Bulk import listeners from Excel file."""
        if pd is None:
            return Response(
                {'error': "Excel import uchun pandas o'rnatilmagan."},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

        serializer = ListenerBulkImportSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        file = serializer.validated_data['file']
        record_type = serializer.validated_data['record_type']

        try:
            # Read all columns as strings to preserve leading zeros
            df = pd.read_excel(BytesIO(file.read()), dtype=str)
            found_columns = list(df.columns)
            print(f"Excel ustunlari: {found_columns}")

            # Flexible column mapping
            column_mapping = {
                'full_name': ['Tinglovchi', 'F.I.SH', 'FIO', 'Ism', 'Ismi', 'F.I.O', 'Familiya'],
                'workplace': ['Asosiy ish joyi', 'Ish joyi', 'Lavozimi', 'Tashkilot', 'Muassasa', 
                              'Ta\'lim muassasasi', 'Qayta tayyorlagan muassasa'],
                'course_type': ['Kursi', 'Kurs', 'Yo\'nalishi', 'Yo\'nalish', 
                               'Qayta tayyorlash kursi', 'Kurs nomi'],
                'series': ['Seriyasi', 'Seriya', 'Sertifikat seriyasi', 'Diplom seriyasi'],
                'number': ['Raqami', 'Raqam', '№', 'Sertifikat raqami', 'Diplom raqami'],
                'duration': ["O'qish muddati (davri)", "O'qish muddati", 'Muddat', 'Davri', 
                            'Kurs davri', 'Boshlanish - tugash'],
            }

            def find_column(possible_names, df_columns):
                df_columns_lower = {col.lower().strip(): col for col in df_columns}
                for name in possible_names:
                    name_lower = name.lower().strip()
                    if name_lower in df_columns_lower:
                        return df_columns_lower[name_lower]
                    for col_lower, col_orig in df_columns_lower.items():
                        if name_lower in col_lower or col_lower in name_lower:
                            return col_orig
                return None

            actual_mapping = {}
            for model_field, possible_names in column_mapping.items():
                found_col = find_column(possible_names, df.columns)
                if found_col:
                    actual_mapping[found_col] = model_field
                    print(f"Topildi: '{found_col}' -> {model_field}")

            created_count = 0
            updated_count = 0
            errors = []

            with transaction.atomic():
                for idx, row in df.iterrows():
                    try:
                        listener_data = {'record_type': record_type}

                        for excel_col, model_field in actual_mapping.items():
                            value = row[excel_col]
                            if pd.notna(value):
                                listener_data[model_field] = str(value).strip()

                        if not listener_data.get('full_name'):
                            continue

                        if not listener_data.get('number'):
                            listener_data['number'] = str(idx + 1).zfill(6)

                        if not listener_data.get('series'):
                            listener_data['series'] = record_type

                        existing = Listener.objects.filter(
                            series=listener_data.get('series', record_type),
                            number=listener_data['number']
                        ).first()

                        if existing:
                            for key, value in listener_data.items():
                                setattr(existing, key, value)
                            existing.save()
                            updated_count += 1
                        else:
                            Listener.objects.create(**listener_data)
                            created_count += 1

                    except Exception as e:
                        errors.append(f"Row {idx + 2}: {str(e)}")

            return Response({
                'success': True,
                'message': f"{created_count} ta yangi yozuv qo'shildi, {updated_count} ta yangilandi.",
                'created': created_count,
                'updated': updated_count,
                'errors': errors[:10] if errors else []
            })

        except Exception as e:
            return Response(
                {'error': f"Faylni o'qishda xatolik: {str(e)}"},
                status=status.HTTP_400_BAD_REQUEST
            )


class TeacherViewSet(viewsets.ModelViewSet):
    """ViewSet for Teacher CRUD operations."""
    queryset = Teacher.objects.filter(is_active=True).order_by('order', 'full_name')
    serializer_class = TeacherSerializer
    permission_classes = [IsAdminOrReadOnly]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_queryset(self):
        queryset = Teacher.objects.all().order_by('order', 'full_name')
        if has_admin_access(self.request):
            return queryset
        return queryset.filter(is_active=True)

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['lang'] = self.request.query_params.get('lang', 'uz')
        return context

    def perform_create(self, serializer):
        serializer.save(is_active=True)


class PersonnelViewSet(viewsets.ModelViewSet):
    """ViewSet for Personnel CRUD operations."""
    queryset = Personnel.objects.filter(is_active=True).order_by('order', 'full_name')
    serializer_class = PersonnelSerializer
    permission_classes = [IsAdminOrReadOnly]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_queryset(self):
        queryset = Personnel.objects.all()
        if not has_admin_access(self.request):
            queryset = queryset.filter(is_active=True)
        category = self.request.query_params.get('category', None)
        if category in ['leadership', 'staff']:
            queryset = queryset.filter(category=category)
        return queryset

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['lang'] = self.request.query_params.get('lang', 'uz')
        return context

    def perform_create(self, serializer):
        serializer.save(is_active=True)


class CourseViewSet(viewsets.ModelViewSet):
    """ViewSet for Course CRUD operations."""
    queryset = Course.objects.filter(is_active=True).order_by('order', 'title')
    serializer_class = CourseSerializer
    permission_classes = [IsAdminOrReadOnly]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_queryset(self):
        queryset = Course.objects.all()
        if not has_admin_access(self.request):
            queryset = queryset.filter(is_active=True)
        course_type = self.request.query_params.get('type', None)
        if course_type in [
            'professional_development',
            'retraining',
            'short_professional_development',
            'profession_learning',
        ]:
            queryset = queryset.filter(course_type=course_type)
        return queryset

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['lang'] = self.request.query_params.get('lang', 'uz')
        return context

    def perform_create(self, serializer):
        serializer.save(is_active=True)


def sort_journal_issues(issues):
    """Sort journal issues primarily by 4-digit year DESC, then issue number DESC, then created_at DESC."""
    import re
    def sort_key(issue):
        y_match = re.search(r'\d{4}', str(issue.year or ''))
        year = int(y_match.group(0)) if y_match else 0
        i_match = re.search(r'\d+', str(issue.issue_number or ''))
        issue_num = int(i_match.group(0)) if i_match else 0
        created = issue.created_at.timestamp() if getattr(issue, 'created_at', None) else 0
        return (year, issue_num, created)
    return sorted(list(issues), key=sort_key, reverse=True)


class JournalIssueViewSet(viewsets.ModelViewSet):
    """ViewSet for JournalIssue CRUD operations."""
    queryset = JournalIssue.objects.filter(is_active=True).order_by('-year', '-created_at')
    serializer_class = JournalIssueSerializer
    permission_classes = [IsAdminOrReadOnly]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_queryset(self):
        queryset = JournalIssue.objects.all().order_by('-year', '-created_at')
        if has_admin_access(self.request):
            return queryset
        return queryset.filter(is_active=True)

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        sorted_items = sort_journal_issues(queryset)
        page = self.paginate_queryset(sorted_items)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(sorted_items, many=True)
        return Response(serializer.data)

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['lang'] = self.request.query_params.get('lang', 'uz')
        return context

    def perform_create(self, serializer):
        serializer.save(is_active=True)


class DocumentViewSet(viewsets.ModelViewSet):
    """ViewSet for Document CRUD operations."""
    queryset = Document.objects.filter(is_active=True).order_by('-created_at')
    serializer_class = DocumentSerializer
    permission_classes = [IsAdminOrReadOnly]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_queryset(self):
        queryset = Document.objects.all()
        if not has_admin_access(self.request):
            queryset = queryset.filter(is_active=True)
        category = self.request.query_params.get('category', None)
        if category in ['regulatory', 'plan', 'open_data', 'library']:
            queryset = queryset.filter(category=category)
        return queryset

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['lang'] = self.request.query_params.get('lang', 'uz')
        return context

    def perform_create(self, serializer):
        serializer.save(is_active=True)


class StatisticsViewSet(viewsets.ViewSet):
    """ViewSet for Statistics (singleton model)."""
    permission_classes = [IsAdminOrReadOnly]

    def list(self, request):
        stats = Statistics.get_instance()
        serializer = StatisticsSerializer(stats, context={'request': request})
        return Response(serializer.data)

    def create(self, request):
        stats = Statistics.get_instance()
        serializer = StatisticsSerializer(stats, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class YearlyStatisticsViewSet(viewsets.ModelViewSet):
    """ViewSet for YearlyStatistics CRUD operations."""
    queryset = YearlyStatistics.objects.all().order_by('-year')
    serializer_class = YearlyStatisticsSerializer
    permission_classes = [IsAdminOrReadOnly]


class AppContentViewSet(viewsets.ViewSet):
    """ViewSet for AppContent (singleton model) - Markaz haqida."""
    permission_classes = [IsAdminOrReadOnly]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def list(self, request):
        content = AppContent.get_instance()
        serializer = AppContentSerializer(content, context={'request': request, 'lang': request.query_params.get('lang', 'uz')})
        return Response(serializer.data)

    def create(self, request):
        content = AppContent.get_instance()
        serializer = AppContentSerializer(content, data=request.data, partial=True, context={'request': request, 'lang': request.query_params.get('lang', 'uz')})
        if serializer.is_valid():
            serializer.save()

            hero_images = request.FILES.getlist('hero_images')
            raw_orders = request.data.getlist('hero_image_orders')
            if hero_images:
                content.hero_images.all().delete()
                parsed_orders = []
                for idx, value in enumerate(raw_orders):
                    try:
                        parsed_orders.append(int(value))
                    except (TypeError, ValueError):
                        parsed_orders.append(idx)
                for idx, image in enumerate(hero_images):
                    AppHeroImage.objects.create(
                        content=content,
                        image=image,
                        order=parsed_orders[idx] if idx < len(parsed_orders) else idx,
                    )

            serializer = AppContentSerializer(content, context={'request': request, 'lang': request.query_params.get('lang', 'uz')})
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class JournalSettingsViewSet(viewsets.ViewSet):
    """ViewSet for JournalSettings (singleton model) - Jurnal sozlamalari."""
    permission_classes = [IsAdminOrReadOnly]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def list(self, request):
        settings = JournalSettings.get_instance()
        serializer = JournalSettingsSerializer(settings, context={'request': request})
        return Response(serializer.data)

    def create(self, request):
        settings = JournalSettings.get_instance()
        serializer = JournalSettingsSerializer(settings, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class InternationalSettingsViewSet(viewsets.ViewSet):
    permission_classes = [IsAdminOrReadOnly]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def list(self, request):
        settings = InternationalSettings.get_instance()
        serializer = InternationalSettingsSerializer(settings, context={'request': request})
        return Response(serializer.data)

    def create(self, request):
        settings = InternationalSettings.get_instance()
        serializer = InternationalSettingsSerializer(settings, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class InternationalPartnerViewSet(viewsets.ModelViewSet):
    queryset = InternationalPartner.objects.all().order_by('order', 'name')
    serializer_class = InternationalPartnerSerializer
    permission_classes = [IsAdminOrReadOnly]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_queryset(self):
        queryset = InternationalPartner.objects.all().order_by('order', 'name')
        if has_admin_access(self.request):
            return queryset
        return queryset.filter(is_active=True)

    def perform_create(self, serializer):
        serializer.save(is_active=True)


class InternationalProjectViewSet(viewsets.ModelViewSet):
    queryset = InternationalProject.objects.all().order_by('order', '-start_date')
    serializer_class = InternationalProjectSerializer
    permission_classes = [IsAdminOrReadOnly]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_queryset(self):
        queryset = InternationalProject.objects.all().order_by('order', '-start_date')
        if has_admin_access(self.request):
            return queryset
        return queryset.filter(is_active=True)

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        project = serializer.save(is_active=True)

        images = request.FILES.getlist('images')
        raw_orders = request.data.getlist('image_orders') if hasattr(request.data, 'getlist') else request.data.get('image_orders', [])
        if not isinstance(raw_orders, list):
            raw_orders = [raw_orders] if raw_orders not in [None, ''] else []
        parsed_orders = []
        for idx, value in enumerate(raw_orders):
            try:
                parsed_orders.append(int(value))
            except (TypeError, ValueError):
                parsed_orders.append(idx)

        for idx, image in enumerate(images):
            image_order = parsed_orders[idx] if idx < len(parsed_orders) else idx
            InternationalProjectImage.objects.create(
                project=project,
                image=image,
                order=image_order,
            )

        return Response(
            InternationalProjectSerializer(project, context={'request': request}).data,
            status=status.HTTP_201_CREATED
        )


class InternationalMediaViewSet(viewsets.ModelViewSet):
    queryset = InternationalMedia.objects.filter(is_active=True).order_by('order', '-created_at')
    serializer_class = InternationalMediaSerializer
    permission_classes = [IsAdminOrReadOnly]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_queryset(self):
        if has_admin_access(self.request, InternationalMedia):
            return InternationalMedia.objects.all().order_by('order', '-created_at')
        return InternationalMedia.objects.filter(is_active=True).order_by('order', '-created_at')


class AntiCorruptionContentViewSet(viewsets.ViewSet):
    permission_classes = [IsAdminOrReadOnly]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def list(self, request):
        obj = AntiCorruptionContent.get_instance()
        serializer = AntiCorruptionContentSerializer(obj, context={'request': request})
        return Response(serializer.data)

    def create(self, request):
        obj = AntiCorruptionContent.get_instance()
        serializer = AntiCorruptionContentSerializer(obj, data=request.data, partial=True, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AntiCorruptionDocumentViewSet(viewsets.ModelViewSet):
    queryset = AntiCorruptionDocument.objects.filter(is_active=True).order_by('order', '-date')
    serializer_class = AntiCorruptionDocumentSerializer
    permission_classes = [IsAdminOrReadOnly]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_queryset(self):
        queryset = AntiCorruptionDocument.objects.all().order_by('order', '-date')
        if not has_admin_access(self.request):
            queryset = queryset.filter(is_active=True)
        cat = self.request.query_params.get('category')
        if cat:
            queryset = queryset.filter(category=cat)
        return queryset

    def perform_create(self, serializer):
        serializer.save(is_active=True)


class AntiCorruptionPostViewSet(viewsets.ModelViewSet):
    queryset = AntiCorruptionPost.objects.filter(is_active=True).prefetch_related('images').order_by('order', '-date')
    serializer_class = AntiCorruptionPostSerializer
    permission_classes = [IsAdminOrReadOnly]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_queryset(self):
        queryset = AntiCorruptionPost.objects.all().prefetch_related('images').order_by('order', '-date')
        if not has_admin_access(self.request):
            queryset = queryset.filter(is_active=True)
        return queryset

    def perform_create(self, serializer):
        serializer.save(is_active=True)

    @action(detail=True, methods=['post'], authentication_classes=[], permission_classes=[permissions.AllowAny])
    def view(self, request, pk=None):
        try:
            post = self.get_object()
            post.views_count = models.F('views_count') + 1
            post.save(update_fields=['views_count'])
            post.refresh_from_db(fields=['views_count'])
            return Response({'views_count': post.views_count})
        except Exception:
            return Response({'status': 'ok'})



class ArtGalleryItemViewSet(viewsets.ModelViewSet):
    queryset = ArtGalleryItem.objects.all().order_by('order', '-created_at')
    serializer_class = ArtGalleryItemSerializer
    permission_classes = [IsAdminOrReadOnly]
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_queryset(self):
        queryset = ArtGalleryItem.objects.all().order_by('order', '-created_at')
        if has_admin_access(self.request):
            return queryset
        return queryset.filter(is_active=True)

    def perform_create(self, serializer):
        serializer.save(is_active=True)


class PublicFormSubmitThrottle(AnonRateThrottle):
    scope = 'public_form_submit'


class AppealViewSet(viewsets.ModelViewSet):
    queryset = Appeal.objects.all().order_by('-created_at')
    serializer_class = AppealSerializer
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_throttles(self):
        if self.action == 'create':
            return [PublicFormSubmitThrottle()]
        return super().get_throttles()

    def get_authenticators(self):
        if getattr(self, 'action', None) == 'create' or (getattr(self, 'request', None) and self.request.method == 'POST'):
            return []
        return super().get_authenticators()

    def get_permissions(self):
        if self.action in ['create']:
            return [permissions.AllowAny()]
        return [IsAdminOnly()]


class ApplicationViewSet(viewsets.ModelViewSet):
    queryset = Application.objects.all().order_by('-created_at')
    serializer_class = ApplicationSerializer
    parser_classes = [MultiPartParser, FormParser, JSONParser]

    def get_throttles(self):
        if self.action == 'create':
            return [PublicFormSubmitThrottle()]
        return super().get_throttles()

    def get_authenticators(self):
        if getattr(self, 'action', None) in ['create', 'track'] or (getattr(self, 'request', None) and self.request.method == 'POST'):
            return []
        return super().get_authenticators()

    def get_permissions(self):
        if self.action in ['create', 'track']:
            return [permissions.AllowAny()]
        return [IsAdminOnly()]

    @action(detail=False, methods=['post'], permission_classes=[permissions.AllowAny])
    def track(self, request):
        """Require both the exact application number and the registered phone."""
        import re
        import secrets
        number = str(request.data.get('q') or '').strip().upper()
        digits = re.sub(r'\D', '', str(request.data.get('phone') or ''))
        if not re.fullmatch(r'(?:QT|MO)-\d{4}-\d{4,}', number) or not re.fullmatch(r'(?:998)?\d{9}', digits):
            return Response({"detail": "Ariza raqami va arizadagi telefon raqamini kiriting."}, status=400)
        application = Application.objects.filter(application_number=number).first()
        expected = re.sub(r'\D', '', application.phone or '') if application else ''
        matches = application is not None and secrets.compare_digest(expected[-9:], digits[-9:])
        data = ApplicationTrackSerializer([application] if matches else [], many=True, context={'request': request}).data
        response = Response(data)
        response['Cache-Control'] = 'no-store'
        return response


from django.views.decorators.cache import cache_page


@api_view(['GET'])
@permission_classes([permissions.IsAdminUser])
def application_file(request, filename):
    """Serve applicant documents only to staff with application view permission."""
    from pathlib import Path
    from django.http import FileResponse, Http404
    from django.shortcuts import get_object_or_404
    if not getattr(request.user, 'has_perm', lambda permission: False)('core.view_application'):
        return Response(status=403)
    safe_name = os.path.basename(str(filename or ''))
    if not safe_name or safe_name != filename:
        raise Http404("Invalid filename")
    name = f'uploads/application/{safe_name}'
    win_name = name.replace('/', '\\')
    application = get_object_or_404(
        Application,
        Q(diploma_file=name) | Q(diploma_supplement_file=name) | Q(portfolio_file=name) |
        Q(diploma_file=win_name) | Q(diploma_supplement_file=win_name) | Q(portfolio_file=win_name)
    )
    field = next(
        field for field in (application.diploma_file, application.diploma_supplement_file, application.portfolio_file)
        if field and field.name.replace('\\', '/') == name
    )
    private_root = Path(getattr(settings, 'PRIVATE_MEDIA_ROOT', settings.BASE_DIR / 'private_media'))
    public_root = Path(settings.MEDIA_ROOT)
    candidate_paths = [private_root / name, public_root / name]
    for candidate in candidate_paths:
        if candidate.is_file():
            response = FileResponse(open(candidate, 'rb'), as_attachment=True, filename=safe_name)
            response['Cache-Control'] = 'private, no-store'
            return response
    response = FileResponse(field.open('rb'), as_attachment=True, filename=safe_name)
    response['Cache-Control'] = 'private, no-store'
    return response

@api_view(['GET'])
@permission_classes([permissions.AllowAny])
@cache_page(60 * 2, cache="content") # Cache for 2 minutes to handle massive traffic, invalidated automatically on admin save
def get_all_data(request):
    """
    Get all data for initial frontend load.
    Returns all active content in a single request.
    """
    logger.info("All data requested from %s", get_client_ip(request))
    lang = request.query_params.get('lang', 'uz')
    ctx = {'request': request, 'lang': lang}
    try:
        data = {
            'news': lambda: NewsSerializer(
                News.objects.filter(is_active=True).select_related('category').prefetch_related('images').order_by('-created_at'),
                many=True,
                context=ctx
            ).data,
            'gallery': lambda: GalleryItemSerializer(
                GalleryItem.objects.filter(is_active=True).prefetch_related('images').order_by('order', '-created_at'),
                many=True,
                context=ctx
            ).data,
            'artGallery': lambda: ArtGalleryItemSerializer(
                ArtGalleryItem.objects.filter(is_active=True).order_by('order', '-created_at'),
                many=True,
                context=ctx
            ).data,
            'appeals': lambda: [],
            'applications': lambda: [],
            'teachers': lambda: TeacherSerializer(
                Teacher.objects.filter(is_active=True).order_by('order', 'full_name'),
                many=True,
                context=ctx
            ).data,
            'courses': lambda: CourseSerializer(
                Course.objects.filter(is_active=True).order_by('order', 'title'),
                many=True,
                context=ctx
            ).data,
            'personnel': lambda: PersonnelSerializer(
                Personnel.objects.filter(is_active=True).order_by('order', 'full_name'),
                many=True,
                context=ctx
            ).data,
            'stats': lambda: StatisticsSerializer(
                Statistics.get_instance(),
                context=ctx
            ).data,
            'documents': lambda: DocumentSerializer(
                Document.objects.filter(is_active=True).order_by('-created_at'),
                many=True,
                context=ctx
            ).data,
            # UZCERT & OWASP A01:2025: Ommaviy PII sizib chiqishini to'xtatish uchun
            # training_plan_records faqat /api/training-plan/search/ orqali qidiriladi.
            'training_plan_records': lambda: [],
            'listeners': lambda: [],
            'journalIssues': lambda: JournalIssueSerializer(
                sort_journal_issues(JournalIssue.objects.filter(is_active=True)),
                many=True,
                context=ctx
            ).data,
            'about': lambda: AppContentSerializer(
                AppContent.get_instance(),
                context=ctx
            ).data,
            'journalSettings': lambda: JournalSettingsSerializer(
                JournalSettings.get_instance(),
                context=ctx
            ).data,
            'internationalSettings': lambda: InternationalSettingsSerializer(
                InternationalSettings.get_instance(),
                context=ctx
            ).data,
            'internationalPartners': lambda: InternationalPartnerSerializer(
                InternationalPartner.objects.filter(is_active=True).order_by('order', 'name'),
                many=True,
                context=ctx
            ).data,
            'internationalProjects': lambda: InternationalProjectSerializer(
                InternationalProject.objects.filter(is_active=True).prefetch_related('images').order_by('order', '-start_date'),
                many=True,
                context=ctx
            ).data,
            'departments': lambda: DepartmentSerializer(
                Department.objects.all().order_by('order', '-created_at'),
                many=True,
                context=ctx
            ).data,
            'pedagogues': lambda: PedagogueSerializer(
                Pedagogue.objects.all().order_by('order', '-created_at'),
                many=True,
                context=ctx
            ).data,
            'pedagogueProjects': lambda: PedagogueProjectSerializer(
                PedagogueProject.objects.all().prefetch_related('images').order_by('-votes_count', '-created_at'),
                many=True,
                context=ctx
            ).data,
            'internationalMedia': lambda: InternationalMediaSerializer(
                InternationalMedia.objects.filter(is_active=True).order_by('order', '-created_at'),
                many=True,
                context=ctx
            ).data,
            'antiCorruption': lambda: {
                'content': AntiCorruptionContentSerializer(AntiCorruptionContent.get_instance(), context=ctx).data,
                'documents': AntiCorruptionDocumentSerializer(AntiCorruptionDocument.objects.filter(is_active=True).order_by('order', '-date'), many=True, context=ctx).data,
                'posts': AntiCorruptionPostSerializer(AntiCorruptionPost.objects.filter(is_active=True).prefetch_related('images').order_by('order', '-date'), many=True, context=ctx).data,
            },
            'surveys': lambda: SurveySerializer(
                get_active_surveys_queryset(),
                many=True,
                context=ctx
            ).data,
        }
        requested = set(request.query_params.get('sections', '').split(',')) - {''}
        if not requested:
            requested = {'about', 'stats', 'courses', 'news', 'departments'}
        return Response({key: load() for key, load in data.items() if key in requested})
    except Exception:
        logger.exception("All data endpoint failed")
        return Response(
            {'detail': "Ma'lumotlarni yuklashda xatolik yuz berdi."},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )


def _login_lock_keys(ip, username):
    norm_user = str(username or '').strip().lower()[:64]
    ip_fail = f"login_failed_count_{ip}"
    ip_lock = f"login_lockout_{ip}"
    user_fail = f"login_failed_user_{norm_user}" if norm_user else None
    user_lock = f"login_lockout_user_{norm_user}" if norm_user else None
    return ip_fail, ip_lock, user_fail, user_lock


def _is_login_locked(cache_obj, ip, username):
    _, ip_lock, _, user_lock = _login_lock_keys(ip, username)
    if cache_obj.get(ip_lock):
        return True
    if user_lock and cache_obj.get(user_lock):
        return True
    return False


def _clear_login_failures(cache_obj, ip, username):
    ip_fail, ip_lock, user_fail, user_lock = _login_lock_keys(ip, username)
    cache_obj.delete(ip_fail)
    cache_obj.delete(ip_lock)
    if user_fail:
        cache_obj.delete(user_fail)
    if user_lock:
        cache_obj.delete(user_lock)


def _record_login_failure(cache_obj, ip, username):
    ip_fail, ip_lock, user_fail, user_lock = _login_lock_keys(ip, username)
    ip_count = (cache_obj.get(ip_fail) or 0) + 1
    user_count = ((cache_obj.get(user_fail) or 0) + 1) if user_fail else 0
    locked = False
    if ip_count >= 5:
        cache_obj.set(ip_lock, True, timeout=900)
        cache_obj.delete(ip_fail)
        locked = True
    else:
        cache_obj.set(ip_fail, ip_count, timeout=900)
    if user_fail:
        if user_count >= 5:
            cache_obj.set(user_lock, True, timeout=900)
            cache_obj.delete(user_fail)
            locked = True
        else:
            cache_obj.set(user_fail, user_count, timeout=900)
    return locked, max(ip_count, user_count)


class LockedTokenObtainPairView(TokenObtainPairView):
    """JWT token endpoint protected by the same IP + account brute-force lockout as custom_login."""

    def post(self, request, *args, **kwargs):
        from django.core.cache import cache
        from rest_framework.exceptions import APIException
        ip = get_client_ip(request)
        username = request.data.get('username')
        if _is_login_locked(cache, ip, username):
            return Response(
                {'detail': "Ko'p marotaba xato login kiritildi. Xavfsizlik yuzasidan tizim 15 daqiqaga bloklandi."},
                status=status.HTTP_429_TOO_MANY_REQUESTS,
            )
        try:
            response = super().post(request, *args, **kwargs)
        except APIException as exc:
            if getattr(exc, 'status_code', 500) in (400, 401, 403):
                locked, _ = _record_login_failure(cache, ip, username)
                if locked:
                    logger.warning("IP %s / user %s locked out on /api/token/", ip, username)
                    return Response(
                        {'detail': "Ko'p marotaba xato login kiritildi. Tizim 15 daqiqaga bloklandi."},
                        status=status.HTTP_429_TOO_MANY_REQUESTS,
                    )
            raise
        if response.status_code == status.HTTP_200_OK:
            _clear_login_failures(cache, ip, username)
            return response
        locked, _ = _record_login_failure(cache, ip, username)
        if locked:
            logger.warning("IP %s / user %s locked out on /api/token/", ip, username)
            return Response(
                {'detail': "Ko'p marotaba xato login kiritildi. Tizim 15 daqiqaga bloklandi."},
                status=status.HTTP_429_TOO_MANY_REQUESTS,
            )
        return response


@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def custom_login(request):
    """
    Custom login endpoint for backward compatibility with brute-force lockout.
    """
    from django.core.cache import cache

    ip = get_client_ip(request)
    username = request.data.get('username')
    password = request.data.get('password')

    if _is_login_locked(cache, ip, username):
        return Response(
            {'success': False, 'message': "Ko'p marotaba xato login kiritildi. Xavfsizlik yuzasidan tizim 15 daqiqaga bloklandi."},
            status=status.HTTP_429_TOO_MANY_REQUESTS
        )

    logger.info("Login attempt for username=%s from ip=%s", username, ip)

    from django.conf import settings

    allow_static = (
        getattr(settings, 'DEBUG', False)
        and getattr(settings, 'ALLOW_STATIC_ADMIN_AUTH', False)
        and bool(getattr(settings, 'STATIC_ADMIN_PASSWORD', ''))
        and bool(getattr(settings, 'STATIC_ADMIN_TOKEN', ''))
    )
    if allow_static and username == settings.STATIC_ADMIN_USERNAME and password == settings.STATIC_ADMIN_PASSWORD:
        logger.info("Static admin login succeeded for username=%s", username)
        _clear_login_failures(cache, ip, username)
        return Response({
            'success': True,
            'token': settings.STATIC_ADMIN_TOKEN,
            'refresh': '',
        })

    from django.contrib.auth import authenticate
    user = authenticate(username=username, password=password)

    if user is not None and user.is_staff:
        from rest_framework_simplejwt.tokens import RefreshToken
        refresh = RefreshToken.for_user(user)
        logger.info("Django admin login succeeded for username=%s", username)
        _clear_login_failures(cache, ip, username)
        return Response({
            'success': True,
            'token': str(refresh.access_token),
            'refresh': str(refresh),
        })

    locked, failed_count = _record_login_failure(cache, ip, username)
    if locked:
        logger.warning("IP %s locked out due to multiple failed login attempts", ip)
        return Response(
            {'success': False, 'message': "Ko'p marotaba xato login kiritildi. Tizim 15 daqiqaga bloklandi."},
            status=status.HTTP_429_TOO_MANY_REQUESTS
        )

    logger.warning("Login failed for username=%s (attempt %d/5)", username, failed_count)

    return Response(
        {'success': False, 'message': f"Login yoki parol noto'g'ri! (Qolgan urinishlar: {5 - failed_count})"},
        status=status.HTTP_401_UNAUTHORIZED
    )


@api_view(['POST'])
@authentication_classes([])
@permission_classes([permissions.AllowAny])
def increment_project_view(request, pk):
    from django.core.cache import cache
    ip = get_client_ip(request)
    cache_key = f"view_proj_lock_{pk}_{ip}"
    try:
        project = PedagogueProject.objects.get(pk=pk)
        if not cache.get(cache_key):
            project.views_count += 1
            project.save(update_fields=['views_count'])
            cache.set(cache_key, True, timeout=300)
        return Response({'views_count': project.views_count})
    except PedagogueProject.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

@api_view(['POST'])
@authentication_classes([])
@permission_classes([permissions.AllowAny])
def increment_news_view(request, pk):
    from django.core.cache import cache
    ip = get_client_ip(request)
    cache_key = f"view_news_lock_{pk}_{ip}"
    try:
        news = News.objects.get(pk=pk, is_active=True)
        if not cache.get(cache_key):
            news.views_count += 1
            news.save(update_fields=['views_count'])
            cache.set(cache_key, True, timeout=300)
        return Response({'views_count': news.views_count})
    except News.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

@api_view(['POST'])
@authentication_classes([])
@permission_classes([permissions.AllowAny])
def increment_department_post_view(request, pk):
    from django.core.cache import cache
    ip = get_client_ip(request)
    cache_key = f"view_dept_lock_{pk}_{ip}"
    try:
        post = DepartmentPost.objects.get(pk=pk, is_active=True)
        if not cache.get(cache_key):
            post.views_count += 1
            post.save(update_fields=['views_count'])
            cache.set(cache_key, True, timeout=300)
        return Response({'views_count': post.views_count})
    except DepartmentPost.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

@api_view(['POST'])
@authentication_classes([])
@permission_classes([permissions.AllowAny])
def increment_project_vote(request, pk):
    from django.core.cache import cache
    ip = get_client_ip(request)
    cache_key = f"vote_lock_{pk}_{ip}"
    if cache.get(cache_key):
        return Response({'detail': "Siz ushbu loyihaga allaqachon ovoz bergansiz. Har bir foydalanuvchi sutkasiga 1 marta ovoz berishi mumkin."}, status=status.HTTP_429_TOO_MANY_REQUESTS)

    try:
        project = PedagogueProject.objects.get(pk=pk)
        project.votes_count += 1
        project.save(update_fields=['votes_count'])
        cache.set(cache_key, True, timeout=86400)
        return Response({'votes_count': project.votes_count})
    except PedagogueProject.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

from django.shortcuts import get_object_or_404
from django.http import HttpResponse
from django.utils.html import escape
from .models import News
import re

@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def share_news_preview(request, pk):
    news = get_object_or_404(News, pk=pk, is_active=True)
    
    title = escape(news.title or '')
    raw_desc = re.sub(r'<[^>]+>', '', news.content)[:200] + '...' if news.content else ''
    description = escape(raw_desc)
    
    image_url = ""
    first_image = news.images.first()
    if first_image and first_image.image:
        image_url = escape(request.build_absolute_uri(first_image.image.url))
        
    frontend_url = escape(f"https://uzbamalaka.uz/news?id={pk}")
    
    html = f"""
    <!DOCTYPE html>
    <html lang="uz">
    <head>
        <meta charset="UTF-8">
        <title>{title}</title>
        <meta property="og:title" content="{title}">
        <meta property="og:description" content="{description}">
        <meta property="og:image" content="{image_url}">
        <meta property="og:url" content="{frontend_url}">
        <meta property="og:type" content="article">
        <script>
            window.location.replace("{frontend_url}");
        </script>
    </head>
    <body>
        <p>Yo'naltirilmoqda... <a href="{frontend_url}">Saytga o'tish</a></p>
    </body>
    </html>
    """
    return HttpResponse(html)

@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def share_journal_preview(request, pk):
    from .models import JournalIssue
    issue = get_object_or_404(JournalIssue, pk=pk, is_active=True)
    
    title = escape(f"Jurnal {issue.year} - {issue.issue_number if issue.issue_number else ''}")
    description = escape(f"O'zBA Malaka oshirish markazi ilmiy jurnali. {issue.year}-yilgi soni.")
    
    image_url = ""
    if issue.thumbnail:
        image_url = escape(request.build_absolute_uri(issue.thumbnail.url))
        
    frontend_url = escape(f"https://uzbamalaka.uz/journal?id={pk}")
    
    html = f"""
    <!DOCTYPE html>
    <html lang="uz">
    <head>
        <meta charset="UTF-8">
        <title>{title}</title>
        <meta property="og:title" content="{title}">
        <meta property="og:description" content="{description}">
        <meta property="og:image" content="{image_url}">
        <meta property="og:url" content="{frontend_url}">
        <meta property="og:type" content="article">
        <script>
            window.location.replace("{frontend_url}");
        </script>
    </head>
    <body>
        <p>Yo'naltirilmoqda... <a href="{frontend_url}">Saytga o'tish</a></p>
    </body>
    </html>
    """
    return HttpResponse(html)


class TrainingPlanSearchThrottle(AnonRateThrottle):
    scope = 'training_plan_search'


def _to_classic_uzbek_latin(text: str) -> str:
    return (
        text.replace('Ö', "O'")
        .replace('ö', "o'")
        .replace('Ğ', "G'")
        .replace('ğ', "g'")
        .replace('Ş', 'Sh')
        .replace('ş', 'sh')
        .replace('Ç', 'Ch')
        .replace('ç', 'ch')
    )


def _uzbek_query_variants(text: str):
    base = {text, to_new_uzbek_alphabet(text), _to_classic_uzbek_latin(text)}
    expanded = set()
    for item in base:
        if item:
            expanded.add(item)
            expanded.add(item.lower())
            expanded.add(item.capitalize())
            expanded.add(item.title())
    return expanded


@api_view(['GET'])
@permission_classes([permissions.AllowAny])
@throttle_classes([TrainingPlanSearchThrottle])
def search_training_plan(request):
    """
    UZCERT & OWASP Top 10 A01:2025: Malaka oshirish rejasidan xavfsiz va cheklangan qidiruv.
    Ommaviy shaxsiy ma'lumotlarni yuklab olish (scraping / PII harvest) xavfini to'xtatadi.
    """
    query = (request.query_params.get('q') or '').strip()
    region = (request.query_params.get('region') or '').strip()

    if not query or len(query) < 3:
        return Response(
            {'error': "Qidiruv so'rovi kamida 3 ta belgidan iborat bo'lishi kerak."},
            status=status.HTTP_400_BAD_REQUEST
        )

    qs = TrainingPlanRecord.objects.filter(is_active=True)
    q_filter = Q()
    for variant in _uzbek_query_variants(query):
        q_filter |= (
            Q(full_name__icontains=variant) |
            Q(workplace__icontains=variant) |
            Q(course_name__icontains=variant) |
            Q(last_training_date__icontains=variant)
        )
    qs = qs.filter(q_filter)

    if region and region.lower() not in ('barchasi', 'barçasi'):
        reg_filter = Q()
        for reg_variant in _uzbek_query_variants(region):
            reg_filter |= Q(region__icontains=reg_variant)
        qs = qs.filter(reg_filter)

    results = qs.order_by('-plan_year', 'order', 'id')[:20]
    serializer = TrainingPlanRecordSerializer(results, many=True, context={'request': request})
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET'])
@authentication_classes([])
@permission_classes([permissions.AllowAny])
def get_training_plan_schedule(request):
    """
    Yillar va oylar kesimida malaka oshirish rejasi ro'yxatini qaytaradi (faqat ommaviy reja maydonlari).
    """
    cache_key = 'training_plan_schedule_v2'
    content_cache = caches['content']
    cached = content_cache.get(cache_key)
    if cached is not None:
        return Response(cached, status=status.HTTP_200_OK)

    records = (
        TrainingPlanRecord.objects
        .filter(is_active=True, plan_year__isnull=False)
        .exclude(plan_month='')
        .order_by('-plan_year', 'order', 'id')
    )

    years_map = {}
    for rec in records:
        year_key = str(rec.plan_year)
        if year_key not in years_map:
            years_map[year_key] = {}
        months_map = years_map[year_key]

        month_key = rec.plan_month
        if month_key not in months_map:
            months_map[month_key] = []

        reg_key, reg_uz = normalize_region(rec.region)
        dir_key, dir_uz = normalize_direction(rec.course_name)
        is_moved_out = (rec.attendance_status == 'moved')
        months_map[month_key].append({
            'id': str(rec.id),
            'fullName': rec.full_name,
            'regionKey': reg_key,
            'regionUz': reg_uz,
            'workplace': rec.workplace,
            'directionKey': dir_key,
            'courseNameUz': dir_uz,
            'attendanceStatus': rec.attendance_status or 'planned',
            'statusLabel': rec.get_status_display_uz(),
            'movedToYear': rec.moved_to_year,
            'movedToMonth': rec.moved_to_month or '',
            'certificateNumber': rec.certificate_number or '',
            'statusNote': rec.status_note or '',
            'isMovedOut': is_moved_out,
            'isMovedIn': False,
        })

        if is_moved_out and rec.moved_to_month:
            target_year_key = str(rec.moved_to_year or rec.plan_year)
            target_months_map = years_map.setdefault(target_year_key, {})
            target_month_list = target_months_map.setdefault(rec.moved_to_month, [])
            from_month_lbl = dict(MONTH_CHOICES).get(rec.plan_month, rec.plan_month.capitalize())
            target_month_list.append({
                'id': f"{rec.id}-moved-in",
                'fullName': rec.full_name,
                'regionKey': reg_key,
                'regionUz': reg_uz,
                'workplace': rec.workplace,
                'directionKey': dir_key,
                'courseNameUz': dir_uz,
                'attendanceStatus': 'moved_in',
                'statusLabel': f"{rec.plan_year}-yil {from_month_lbl} oyidan ko'chirildi",
                'movedFromYear': rec.plan_year,
                'movedFromMonth': rec.plan_month,
                'certificateNumber': '',
                'statusNote': rec.status_note or '',
                'isMovedOut': False,
                'isMovedIn': True,
            })

    payload = []
    for year_key in sorted(years_map.keys(), key=lambda y: int(y), reverse=True):
        months_map = years_map[year_key]
        months_list = []
        total_count = 0
        for m_key, m_label in MONTH_CHOICES:
            trainees = months_map.get(m_key)
            if trainees:
                total_count += sum(1 for item in trainees if not item.get('isMovedIn'))
                months_list.append({
                    'key': m_key,
                    'labelUz': m_label,
                    'trainees': trainees,
                })
        if months_list:
            payload.append({
                'year': year_key,
                'totalCount': total_count,
                'months': months_list,
            })

    content_cache.set(cache_key, payload, timeout=3600)
    return Response(payload, status=status.HTTP_200_OK)


class TrainingPlanRecordViewSet(viewsets.ModelViewSet):
    """
    Malaka oshirish rejasini boshqarish.
    Faqat autentifikatsiyadan o'tgan administratorlar uchun to'liq ro'yxat ruxsat etiladi.
    """
    queryset = TrainingPlanRecord.objects.all().order_by('-plan_year', 'order', 'id')
    serializer_class = TrainingPlanRecordSerializer
    permission_classes = [IsAdminOnly]


from django.db import transaction
from django.utils import timezone
import hashlib
from .models import Survey, SurveyQuestion, SurveyResponse, SurveyAnswer, SurveyParticipation
from .serializers import SurveySerializer


def get_active_surveys_queryset():
    now = timezone.now()
    qs = Survey.objects.filter(is_active=True, status='active').prefetch_related('questions')
    qs = qs.filter(Q(start_date__isnull=True) | Q(start_date__lte=now))
    qs = qs.filter(Q(end_date__isnull=True) | Q(end_date__gte=now))
    return qs.order_by('order', '-created_at')


class SurveyViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Tinglovchilar uchun faol so'rovnomalarni olish va anonim/ochiq javob yuborish API.
    """
    serializer_class = SurveySerializer
    permission_classes = [permissions.AllowAny]
    authentication_classes = []
    pagination_class = None

    def get_queryset(self):
        return get_active_surveys_queryset()

    def get_serializer_context(self):
        ctx = super().get_serializer_context()
        ctx['lang'] = self.request.query_params.get('lang', 'uz')
        return ctx

    @action(detail=True, methods=['post'], permission_classes=[permissions.AllowAny], authentication_classes=[])
    def submit(self, request, pk=None):
        survey = get_object_or_404(get_active_surveys_queryset(), pk=pk)
        payload = request.data or {}
        answers_data = payload.get('answers') or []
        client_token = (payload.get('participation_token') or '').strip()

        if not isinstance(answers_data, list) or len(answers_data) == 0:
            return Response(
                {'detail': "Iltimos, so'rovnoma savollariga javob bering."},
                status=status.HTTP_400_BAD_REQUEST
            )

        token_hash = ''
        if client_token:
            token_hash = hashlib.sha256(f"survey:{survey.id}:{client_token}".encode('utf-8')).hexdigest()
            if not survey.allow_multiple and SurveyParticipation.objects.filter(survey=survey, token_hash=token_hash).exists():
                return Response(
                    {'detail': "Siz ushbu so‘rovnomada avval qatnashgansiz. Ishtirokingiz uchun rahmat!"},
                    status=status.HTTP_400_BAD_REQUEST
                )

        questions = {q.id: q for q in survey.questions.all()}
        ans_by_qid = {}
        for item in answers_data:
            if not isinstance(item, dict):
                continue
            try:
                qid = int(item.get('question_id'))
            except (TypeError, ValueError):
                continue
            if qid in questions:
                ans_by_qid[qid] = item

        # Validate required questions
        for qid, q in questions.items():
            if not q.is_required:
                continue
            submitted = ans_by_qid.get(qid) or {}
            sel = submitted.get('selected_options') or []
            txt = (submitted.get('text_answer') or '').strip()
            rating = submitted.get('rating_value')
            has_val = bool(sel) or bool(txt) or (rating is not None)
            if not has_val:
                return Response(
                    {
                        'detail': f"{q.order}-savol majburiy. Iltimos, javob belgilang.",
                        'missing_question_id': q.id,
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

        # Normalize translated option labels back to canonical UZ option labels for accurate statistics
        with transaction.atomic():
            respondent_name = '' if survey.is_anonymous else (payload.get('respondent_name') or '').strip()[:255]
            course_name = (payload.get('course_name') or '').strip()[:255]

            resp_obj = SurveyResponse.objects.create(
                survey=survey,
                respondent_name=respondent_name,
                course_name=course_name,
            )

            for qid, q in questions.items():
                sub = ans_by_qid.get(qid)
                if not sub:
                    continue
                raw_selected = sub.get('selected_options') or []
                if isinstance(raw_selected, str):
                    raw_selected = [raw_selected]

                canonical_opts = list(q.options_json or [])
                ru_opts = list(q.options_ru_json or [])
                en_opts = list(q.options_en_json or [])

                normalized_selected = []
                for s_val in raw_selected:
                    s_str = str(s_val).strip()
                    if not s_str:
                        continue
                    if s_str in canonical_opts:
                        normalized_selected.append(s_str)
                    elif s_str in ru_opts and ru_opts.index(s_str) < len(canonical_opts):
                        normalized_selected.append(canonical_opts[ru_opts.index(s_str)])
                    elif s_str in en_opts and en_opts.index(s_str) < len(canonical_opts):
                        normalized_selected.append(canonical_opts[en_opts.index(s_str)])
                    else:
                        normalized_selected.append(s_str)

                txt = (sub.get('text_answer') or '').strip()[:4000]
                rating = sub.get('rating_value')
                try:
                    rating = int(rating) if rating is not None and str(rating).strip() != '' else None
                except (TypeError, ValueError):
                    rating = None

                if normalized_selected or txt or rating is not None:
                    SurveyAnswer.objects.create(
                        response=resp_obj,
                        question=q,
                        selected_options=normalized_selected,
                        text_answer=txt,
                        rating_value=rating,
                    )

            if token_hash and not survey.allow_multiple:
                SurveyParticipation.objects.get_or_create(survey=survey, token_hash=token_hash)

        return Response({'success': True}, status=status.HTTP_201_CREATED)

