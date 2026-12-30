"""
Django settings for markaz_backend project.
Production-ready configuration following Django best practices.
"""

import importlib.util
import os
from pathlib import Path
from datetime import timedelta
try:
    import pymysql
    pymysql.install_as_MySQLdb()
except ImportError:
    pass

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


def load_env_file(env_path):
    if not env_path.exists():
        return

    for raw_line in env_path.read_text(encoding='utf-8').splitlines():
        line = raw_line.strip()
        if not line or line.startswith('#') or '=' not in line:
            continue

        key, value = line.split('=', 1)
        os.environ.setdefault(key.strip(), value.strip())


def env(key, default=None, cast=None):
    value = os.environ.get(key, default)
    if cast is bool:
        return str(value).lower() in {'1', 'true', 'yes', 'on'}
    return value


load_env_file(BASE_DIR / '.env')

def _load_or_create_secret_key():
    """
    Kalit .env dagi DJANGO_SECRET_KEY dan olinadi. Agar berilmagan bo'lsa, serverda bir marta
    tasodifiy kalit yaratilib .django_secret_key fayliga saqlanadi (git ga kirmaydi).
    Kodda qattiq yozilgan (hardcoded) kalit ishlatilmaydi.
    """
    key = env('DJANGO_SECRET_KEY', '')
    if key and key != 'change-me':
        return key
    key_file = BASE_DIR / '.django_secret_key'
    try:
        if key_file.exists():
            saved = key_file.read_text(encoding='utf-8').strip()
            if len(saved) >= 50:
                return saved
        from django.core.management.utils import get_random_secret_key
        new_key = get_random_secret_key()
        key_file.write_text(new_key, encoding='utf-8')
        try:
            os.chmod(key_file, 0o600)
        except OSError:
            pass
        return new_key
    except OSError:
        import secrets
        return secrets.token_urlsafe(64)


# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = _load_or_create_secret_key()

# SECURITY WARNING: don't run with debug turned on in production!
# UZCERT & OWASP: cPanel production muhitida (/home/uzbamala) DEBUG majburiy False bo'ladi
IS_CPANEL_PRODUCTION = os.path.exists('/home/uzbamala')
DEBUG = False if IS_CPANEL_PRODUCTION else env('DEBUG', False, cast=bool)

# Secure deployment settings
SESSION_COOKIE_SECURE = env('SESSION_COOKIE_SECURE', True, cast=bool)
CSRF_COOKIE_SECURE = env('CSRF_COOKIE_SECURE', True, cast=bool)
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = 'Lax'
CSRF_COOKIE_SAMESITE = 'Lax'
SESSION_COOKIE_AGE = 8 * 60 * 60  # Admin sessiyasi 8 soat
SESSION_EXPIRE_AT_BROWSER_CLOSE = True
SECURE_CROSS_ORIGIN_OPENER_POLICY = 'same-origin'
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
USE_X_FORWARDED_HOST = True
SECURE_SSL_REDIRECT = env('SECURE_SSL_REDIRECT', not DEBUG, cast=bool)
SECURE_HSTS_SECONDS = int(env('SECURE_HSTS_SECONDS', 31536000))
SECURE_HSTS_INCLUDE_SUBDOMAINS = env('SECURE_HSTS_INCLUDE_SUBDOMAINS', True, cast=bool)
SECURE_HSTS_PRELOAD = env('SECURE_HSTS_PRELOAD', True, cast=bool)
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_BROWSER_XSS_FILTER = True
X_FRAME_OPTIONS = 'SAMEORIGIN'

ALLOWED_HOSTS = [
    'uzbamalaka.uz',
    'www.uzbamalaka.uz',
    'localhost',
    '127.0.0.1',
    'testserver',
]

if DEBUG:
    ALLOWED_HOSTS += ['*']


CSRF_TRUSTED_ORIGINS = [
    'https://uzbamalaka.uz',
    'https://www.uzbamalaka.uz',
]

if DEBUG:
    CSRF_TRUSTED_ORIGINS += [
        'http://localhost:3000',
        'http://127.0.0.1:3000',
        'http://localhost:8000',
        'http://127.0.0.1:8000',
    ]


# Application definition

INSTALLED_APPS = [
    'jazzmin',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # Third-party apps
    'rest_framework',
    'rest_framework_simplejwt',
    'corsheaders',
    
    # Local apps
    'core.apps.CoreConfig',
]

JAZZMIN_SETTINGS = {
    "site_title": "Markaz Executive Admin",
    "site_header": "Markaz Boshqaruvi",
    "site_brand": "MARKAZ ADMIN",
    "site_logo_classes": "img-circle",
    "welcome_sign": "Badiiy Ta'lim Markazi — Boshqaruv Tizimiga Xush Kelibsiz",
    "copyright": "O'zbekiston Badiiy Akademiyasi Huzuridagi Markaz",
    "search_model": ["core.Personnel", "core.Teacher", "core.Course", "core.TrainingPlanRecord", "core.News"],
    "show_sidebar": True,
    "navigation_expanded": True,
    "custom_css": "css/custom_jazzmin.css",
    "topmenu_links": [
        {"name": "Bosh sahifa", "url": "admin:index", "permissions": ["auth.view_user"]},
        {"name": "Yillik reja (Kalendar)", "url": "admin:core_trainingplancalendar_changelist", "permissions": ["core.view_trainingplancalendar"]},
        {"name": "Malaka oshirish rejasi", "url": "admin:core_trainingplanrecord_changelist", "permissions": ["core.view_trainingplanrecord"]},
        {"name": "Reja Excel yuklash", "url": "admin:trainingplan_import_excel", "permissions": ["core.add_trainingplanrecord"]},
        {"model": "core.AppContent"},
        {"model": "core.News"},
        {"model": "core.Course"},
    ],
    "order_with_respect_to": [
        "core.TrainingPlanCalendar",
        "core.TrainingPlanRecord",
        "core.AppContent",
        "core.Department",
        "core.DepartmentPost",
        "core.Personnel",
        "core.Teacher",
        "core.Pedagogue",
        "core.Course",
        "core.Listener",
        "core.YearlyStatistics",
        "core.Statistics",
        "core.News",
        "core.NewsCategory",
        "core.GalleryItem",
        "core.ArtGalleryItem",
        "core.JournalIssue",
        "core.JournalSettings",
        "core.Document",
        "core.AntiCorruptionContent",
        "core.AntiCorruptionPost",
        "core.AntiCorruptionDocument",
        "core.Survey",
        "core.SurveyResponse",
        "core.Appeal",
        "core.Application",
        "core.InternationalSettings",
        "core.InternationalPartner",
        "core.InternationalProject",
    ],
    "icons": {
        "auth": "fas fa-shield-alt",
        "auth.user": "fas fa-user-shield",
        "auth.Group": "fas fa-users-cog",
        "core.AppContent": "fas fa-university",
        "core.Department": "fas fa-sitemap",
        "core.DepartmentPost": "fas fa-laptop-code",
        "core.DepartmentTask": "fas fa-tasks",
        "core.Personnel": "fas fa-user-tie",
        "core.Teacher": "fas fa-chalkboard-teacher",
        "core.Pedagogue": "fas fa-user-graduate",
        "core.PedagogueProject": "fas fa-award",
        "core.Course": "fas fa-graduation-cap",
        "core.TrainingPlanCalendar": "fas fa-calendar-check",
        "core.TrainingPlanRecord": "fas fa-calendar-alt",
        "core.Listener": "fas fa-id-card",
        "core.YearlyStatistics": "fas fa-chart-line",
        "core.Statistics": "fas fa-chart-bar",
        "core.News": "fas fa-newspaper",
        "core.NewsCategory": "fas fa-tags",
        "core.GalleryItem": "fas fa-images",
        "core.ArtGalleryItem": "fas fa-paint-brush",
        "core.JournalIssue": "fas fa-book-open",
        "core.JournalSettings": "fas fa-sliders-h",
        "core.Document": "fas fa-file-pdf",
        "core.AntiCorruptionContent": "fas fa-shield-alt",
        "core.AntiCorruptionPost": "fas fa-bullhorn",
        "core.AntiCorruptionDocument": "fas fa-file-contract",
        "core.Survey": "fas fa-poll-h",
        "core.SurveyResponse": "fas fa-clipboard-check",
        "core.Appeal": "fas fa-comment-dots",
        "core.Application": "fas fa-paper-plane",
        "core.InternationalSettings": "fas fa-globe-americas",
        "core.InternationalPartner": "fas fa-handshake",
        "core.InternationalProject": "fas fa-project-diagram",
        "core.InternationalMedia": "fas fa-photo-video",
    },
    "default_icon_parents": "fas fa-folder",
    "default_icon_children": "fas fa-circle",
    "related_modal_active": True,
    "show_ui_builder": False,
    "changeform_format": "horizontal_tabs",
}

JAZZMIN_UI_TWEAKS = {
    "navbar_small_text": False,
    "footer_small_text": False,
    "body_small_text": False,
    "brand_small_text": False,
    "brand_colour": "navbar-dark",
    "accent": "accent-primary",
    "navbar": "navbar-dark navbar-navy",
    "no_navbar_border": True,
    "navbar_double_row": False,
    "sidebar": "sidebar-dark-indigo",
    "sidebar_nav_small_text": False,
    "sidebar_disable_expand": False,
    "sidebar_nav_child_indent": True,
    "sidebar_nav_compact_style": False,
    "sidebar_nav_legacy_style": False,
    "sidebar_nav_flat_style": True,
    "theme": "pulse",
    "dark_mode_theme": None,
    "button_classes": {
        "primary": "btn-primary",
        "secondary": "btn-secondary",
        "info": "btn-info",
        "warning": "btn-warning",
        "danger": "btn-danger",
        "success": "btn-success"
    }
}

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'core.middleware.SecurityHeadersMiddleware',
    'core.middleware.AdminIPAllowlistMiddleware',
    'core.middleware.AdminLoginBruteForceMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

if importlib.util.find_spec("whitenoise"):
    MIDDLEWARE.insert(2, 'whitenoise.middleware.WhiteNoiseMiddleware')

ROOT_URLCONF = 'markaz_backend.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'markaz_backend.wsgi.application'


# Database
# https://docs.djangoproject.com/en/4.2/ref/settings/#databases

_db_engine = env('DB_ENGINE', 'django.db.backends.sqlite3')
if not _db_engine:
    _db_engine = 'django.db.backends.sqlite3'
_db_options = {}
if 'postgresql' in _db_engine:
    _db_options = {
        'connect_timeout': int(env('DB_CONNECT_TIMEOUT', 5)),
        'application_name': env('DB_APPLICATION_NAME', 'markaz_backend'),
    }

DATABASES = {
    'default': {
        'ENGINE': _db_engine,
        'NAME': BASE_DIR / env('DB_NAME', 'db.sqlite3') if 'sqlite' in _db_engine else env('DB_NAME', 'sayt_db'),
        'USER': env('DB_USER', ''),
        'PASSWORD': env('DB_PASSWORD', ''),
        'HOST': env('DB_HOST', '127.0.0.1'),
        'PORT': env('DB_PORT', '3306'),
        'OPTIONS': {'charset': 'utf8mb4'} if 'mysql' in _db_engine else {'timeout': 30} if 'sqlite' in _db_engine else {},
    }
}



# Password validation
# https://docs.djangoproject.com/en/4.2/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
# https://docs.djangoproject.com/en/4.2/topics/i18n/

LANGUAGE_CODE = 'uz'

TIME_ZONE = 'Asia/Tashkent'

USE_I18N = True

USE_TZ = True


STATIC_URL = '/static/'
if os.path.exists('/home/uzbamala/public_html'):
    STATIC_ROOT = '/home/uzbamala/public_html/static'
    MEDIA_ROOT = '/home/uzbamala/public_html/media'
else:
    STATIC_ROOT = BASE_DIR / 'staticfiles'
    MEDIA_ROOT = BASE_DIR / 'media'

STATICFILES_DIRS = [
    BASE_DIR / 'core' / 'static',
]
if importlib.util.find_spec("whitenoise"):
    STATICFILES_STORAGE = 'whitenoise.storage.CompressedStaticFilesStorage'

# Media files (User uploads)
MEDIA_URL = '/media/'
# Private storage outside public_html for sensitive applicant documents (diplomas, portfolios)
PRIVATE_MEDIA_ROOT = BASE_DIR / 'private_media'


# Default primary key field type
# https://docs.djangoproject.com/en/4.2/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

SITE_NAME = env('SITE_NAME', "Sayt boshqaruv paneli")


# Django REST Framework
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'core.authentication.StaticAdminAuthentication',
        'rest_framework_simplejwt.authentication.JWTAuthentication',
        'rest_framework.authentication.SessionAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.AllowAny',
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 20,
    'DEFAULT_RENDERER_CLASSES': [
        'rest_framework.renderers.JSONRenderer',
    ] if not DEBUG else [
        'rest_framework.renderers.JSONRenderer',
        'rest_framework.renderers.BrowsableAPIRenderer',
    ],
    'DEFAULT_THROTTLE_CLASSES': [
        'rest_framework.throttling.AnonRateThrottle',
        'rest_framework.throttling.UserRateThrottle',
    ],
    'DEFAULT_THROTTLE_RATES': {
        'anon': '120/minute',
        'user': '600/minute',
        'training_plan_search': '30/minute',
        'certificate_search': '15/minute',
        'login_attempt': '10/minute',
        'public_form_submit': '10/hour',
    },
    'NUM_PROXIES': int(env('NUM_TRUSTED_PROXIES', 1)),
}

NUM_TRUSTED_PROXIES = int(env('NUM_TRUSTED_PROXIES', 1))

# JWT Settings
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=30),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=1),
    'ROTATE_REFRESH_TOKENS': False,
    'BLACKLIST_AFTER_ROTATION': False,
    'UPDATE_LAST_LOGIN': True,
}


# CORS Settings
CORS_ALLOWED_ORIGINS = os.environ.get(
    'CORS_ALLOWED_ORIGINS',
    env(
        'CORS_ALLOWED_ORIGINS',
        'https://uzbamalaka.uz,https://www.uzbamalaka.uz,http://localhost:3000,http://localhost:5173,http://127.0.0.1:3000,http://127.0.0.1:5173'
    )
).split(',')

CORS_ALLOW_CREDENTIALS = True

# Allow all origins in development
if DEBUG:
    CORS_ALLOW_ALL_ORIGINS = True


# File Upload Settings
FILE_UPLOAD_MAX_MEMORY_SIZE = 25 * 1024 * 1024  # 25 MB
DATA_UPLOAD_MAX_MEMORY_SIZE = 25 * 1024 * 1024  # 25 MB

LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'standard': {
            'format': '%(asctime)s [%(levelname)s] %(name)s: %(message)s',
        },
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'standard',
        },
    },
    'loggers': {
        'core': {
            'handlers': ['console'],
            'level': 'INFO',
            'propagate': False,
        },
        'django.db.backends': {
            'handlers': ['console'],
            'level': 'ERROR',
            'propagate': False,
        },
    },
}

STATIC_ADMIN_USERNAME = env('STATIC_ADMIN_USERNAME', 'admin')
STATIC_ADMIN_PASSWORD = env('STATIC_ADMIN_PASSWORD', '')
STATIC_ADMIN_TOKEN = env('STATIC_ADMIN_TOKEN', '')

# Admin access hardening
ADMIN_URL = (env('ADMIN_URL', 'admin/') or 'admin/').strip('/') + '/'
ADMIN_ALLOWED_IPS = [
    ip.strip() for ip in str(env('ADMIN_ALLOWED_IPS', '') or '').split(',') if ip.strip()
]

CACHES = {
    'content': {
        'BACKEND': 'django.core.cache.backends.filebased.FileBasedCache',
        'LOCATION': BASE_DIR / 'content_cache',
        'TIMEOUT': 120,
    },
    'default': {
        'BACKEND': 'django.core.cache.backends.filebased.FileBasedCache',
        'LOCATION': BASE_DIR / 'django_cache',
        'TIMEOUT': 300,
    }
}
