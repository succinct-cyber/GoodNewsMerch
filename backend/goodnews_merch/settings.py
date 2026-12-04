from pathlib import Path
import dj_database_url
from decouple import config

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = config('SECRET_KEY')
DEBUG = config('DEBUG', default=False, cast=bool)

ALLOWED_HOSTS = [
    h.strip()
    for h in config(
        'ALLOWED_HOSTS',
        default='.railway.app,.up.railway.app,localhost,127.0.0.1,api.goodnewsmerch.store,goodnewsmerch.onrender.com'
    ).split(',')
    if h.strip()
]

# _csrf_from_env = config('CSRF_TRUSTED_ORIGINS', default='CORS_ALLOWED_ORIGINS + ["https://api.goodnewsmerch.store"]')
# CSRF_TRUSTED_ORIGINS = [
#     'https://goodnewsmerch.store',
#     'https://www.goodnewsmerch.store',
#     'http://localhost:3000',
# ] + [
#     o.strip() for o in _csrf_from_env.split(',')
#     if o.strip()
# ]

FRONTEND_URL = config("FRONTEND_URL", default="http://localhost:3000").split(",")[0].strip().rstrip("/")

CORS_ALLOWED_ORIGINS = [o.strip() for o in config("CORS_ALLOWED_ORIGINS", default=FRONTEND_URL).split(",") if o.strip()]
CSRF_TRUSTED_ORIGINS = CORS_ALLOWED_ORIGINS + ["https://api.goodnewsmerch.store"]

for _host in ALLOWED_HOSTS:
    if _host.startswith('.'):
        continue
    _origin = f'https://{_host}'
    if _origin not in CSRF_TRUSTED_ORIGINS:
        CSRF_TRUSTED_ORIGINS.append(_origin)
    _origin_http = f'http://{_host}'
    if DEBUG and _origin_http not in CSRF_TRUSTED_ORIGINS:
        CSRF_TRUSTED_ORIGINS.append(_origin_http)

if not DEBUG:
    SECURE_BROWSER_XSS_FILTER = True
    SECURE_CONTENT_TYPE_NOSNIFF = True
    X_FRAME_OPTIONS = 'DENY'
    SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
    USE_X_FORWARDED_HOST = True

# ── Cloudinary credentials ─────────────────────────────────────
_CLOUD_NAME   = config('CLOUDINARY_CLOUD_NAME', default='')
_CLOUD_KEY    = config('CLOUDINARY_API_KEY', default='')
_CLOUD_SECRET = config('CLOUDINARY_API_SECRET', default='')
USE_CLOUDINARY = bool(_CLOUD_NAME and _CLOUD_KEY and _CLOUD_SECRET)

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'category',
    'store',
    'cart',
    'orders',
    'accounts',
    'anymail',
    'api',
    'rest_framework',
    'rest_framework_simplejwt.token_blacklist',
    'corsheaders',
]

if USE_CLOUDINARY:
    INSTALLED_APPS += ['cloudinary_storage', 'cloudinary']

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    'goodnews_merch.middleware.NoIndexMiddleware',  # nothing served by Django should ever appear in Google
]

ROOT_URLCONF = 'goodnews_merch.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'cart.context_processors.counter',
            ],
        },
    },
]

WSGI_APPLICATION = 'goodnews_merch.wsgi.application'

_raw_database_url = config('DATABASE_URL', default='')
_database_url = (
    _raw_database_url.strip().strip('"').strip("'").rstrip('\\').strip()
    if isinstance(_raw_database_url, str)
    else ''
)

def _sqlite_db():
    return {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': BASE_DIR / 'db.sqlite3',
        }
    }

if _database_url and '://' in _database_url:
    try:
        DATABASES = {
            'default': dj_database_url.parse(
                _database_url,
                conn_max_age=600,
                ssl_require=not DEBUG,
            )
        }
    except Exception as exc:
        if not DEBUG:
            raise ValueError(
                f"Invalid DATABASE_URL value. Got: {_raw_database_url!r} "
                f"(sanitized to {_database_url!r}). "
                "Expected e.g. postgres://user:pass@host:port/dbname"
            ) from exc
        DATABASES = _sqlite_db()
else:
    DATABASES = _sqlite_db()

EMAIL_BACKEND = 'anymail.backends.brevo.EmailBackend'
ANYMAIL = {
    'BREVO_API_KEY': config('BREVO_API_KEY', default=''),
}
DEFAULT_FROM_EMAIL = config(
    'DEFAULT_FROM_EMAIL',
    default='Yomi from GoodNews Merch <info@goodnewsmerch.store>'
)

PAYSTACK_PUBLIC_KEY = config('PAYSTACK_PUBLIC_KEY', default='')
PAYSTACK_SECRET_KEY = config('PAYSTACK_SECRET_KEY', default='')
PAYSTACK_LIVE       = config('PAYSTACK_LIVE', default=False, cast=bool)

FLUTTERWAVE_PUBLIC_KEY = config('FLUTTERWAVE_PUBLIC_KEY', default='')
FLUTTERWAVE_SECRET_KEY = config('FLUTTERWAVE_SECRET_KEY', default='')

# ── Static files ───────────────────────────────────────────────
STATIC_URL    = '/static/'
STATIC_ROOT   = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [BASE_DIR / 'static']

# ── Media files ────────────────────────────────────────────────
MEDIA_URL  = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# ── Storage backends ───────────────────────────────────────────
STORAGES = {
    "default": {
        # ✅ Cloudinary for media when credentials exist, filesystem otherwise
        "BACKEND": (
            'cloudinary_storage.storage.MediaCloudinaryStorage'
            if USE_CLOUDINARY
            else 'django.core.files.storage.FileSystemStorage'
        ),
    },
    "staticfiles": {
        # ✅ WhiteNoise for static files in production, plain in dev
        "BACKEND": (
            'whitenoise.storage.CompressedStaticFilesStorage'
            if not DEBUG
            else 'django.contrib.staticfiles.storage.StaticFilesStorage'
        ),
    },
}

if USE_CLOUDINARY:
    CLOUDINARY_STORAGE = {
        'CLOUD_NAME': _CLOUD_NAME,
        'API_KEY'   : _CLOUD_KEY,
        'API_SECRET': _CLOUD_SECRET,
    }

REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 20,
    "DEFAULT_THROTTLE_CLASSES": ["rest_framework.throttling.ScopedRateThrottle"],
    "DEFAULT_THROTTLE_RATES": {"register": "5/hour", "login": "10/min"},
    "NUM_PROXIES": 1,
}

TURNSTILE_SECRET = config("TURNSTILE_SECRET")

from corsheaders.defaults import default_headers


# CORS_ALLOWED_ORIGINS = [
#     'https://goodnewsmerch.store',
#     'https://www.goodnewsmerch.store',
#     'http://localhost:3000',
#     'http://localhost:8000',
# ]
CORS_ALLOW_HEADERS = list(default_headers) + ['x-cart-id']

CORS_ALLOW_CREDENTIALS = True

GOOGLE_CLIENT_ID = config('GOOGLE_CLIENT_ID', default='')
GOOGLE_CLIENT_SECRET = config('GOOGLE_CLIENT_SECRET', default='')


from datetime import timedelta
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME' : timedelta(days=1),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=30),
    'ROTATE_REFRESH_TOKENS' : True,
    'BLACKLIST_AFTER_ROTATE': True,
}

# ── Google OAuth ───────────────────────────────────────────────
GOOGLE_CLIENT_ID = config('GOOGLE_CLIENT_ID', default='')
GOOGLE_CLIENT_SECRET = config('GOOGLE_CLIENT_SECRET', default='')

AUTH_USER_MODEL = 'accounts.Account'

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'en-us'
TIME_ZONE     = 'Africa/Lagos'
USE_I18N      = True
USE_TZ        = True

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

from django.contrib.messages import constants as messages
MESSAGE_TAGS = {messages.ERROR: 'danger'}