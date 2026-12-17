from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-+y@5cl*y$#w_a9oyxstb%9rq#h=(b7n*6he)!9^*7$3jz2lcws'

# PRODUCTION: Debug off
DEBUG = True

# Replace with your server IP / domain
# ALLOWED_HOSTS = [
#     "127.0.0.1",
#     "localhost",
#     "13.200.245.67",
#     "xpredictlabs.com",
# ]
ALLOWED_HOSTS = ["*"]
#"xpredictlabs.com", ""
# Application definition
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "website",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "xpredictlabs.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [os.path.join(BASE_DIR, "templates")],  # central templates dir
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "xpredictlabs.wsgi.application"

# Database (SQLite for now; can switch to PostgreSQL later)
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# Internationalization
LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

# Static files
STATIC_URL = "/static/"
STATICFILES_DIRS = [os.path.join(BASE_DIR, "static")]  # dev static
STATIC_ROOT = os.path.join(BASE_DIR, "staticfiles")    # collected static for production

# Media files
MEDIA_URL = "/media/"
MEDIA_ROOT = os.path.join(BASE_DIR, "media")

# Default PK
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# Login redirect
LOGIN_REDIRECT_URL = "/"

# CSRF_COOKIE_SECURE = False
# SESSION_COOKIE_SECURE = False
# SECURE_SSL_REDIRECT = False

# CSRF_TRUSTED_ORIGINS = [
#     "http://127.0.0.1:9001",
#     "http://127.0.0.1:9003",
#     "http://127.0.0.1:9004",
#     "http://13.200.245.67:9001",
#     "http://13.200.245.67:9003",
#     "http://13.200.245.67:9004",
#     "http://xpredictlabs.com",
#     "http://xpredictlabs.com:9001",
#     "http://xpredictlabs.com:9003",
#     "http://xpredictlabs.com:9004",
#     "https://xpredictlabs.com",   # if nginx serves SSL in production
# ]
