import os
from pathlib import Path
import dotenv

# Directorio base del proyecto (src)
BASE_DIR = Path(__file__).resolve().parent.parent

# Cargar variables de entorno desde la raíz del repositorio
dotenv.load_dotenv(BASE_DIR.parent / '.env')

SECRET_KEY = os.getenv('DJANGO_SECRET_KEY', 'django-insecure-dev-key-change-in-prod')
DEBUG = os.getenv('DEBUG', 'True') == 'True'
ALLOWED_HOSTS = os.getenv('ALLOWED_HOSTS', '*').split(',')

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django.contrib.gis',  # Motor espacial PostGIS
    'corsheaders',         # Manejo de CORS
    'storages',            # Integración de almacenamiento MinIO
    'app.authentication.apps.AuthenticationConfig',
]


AUTH_USER_MODEL = 'authentication.User'

JWT_ACCESS_TOKEN_LIFETIME = 900       # 15 minutos
JWT_REFRESH_TOKEN_CUSTOMER = 604800   # 7 días
JWT_REFRESH_TOKEN_ADMIN = 43200       # 12 horas


MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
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

WSGI_APPLICATION = 'config.wsgi.application'
ASGI_APPLICATION = 'config.asgi.application'

# Configuración de Base de Datos Espacial (PostGIS + PgBouncer)
DATABASES = {
    'default': {
        'ENGINE': 'django.contrib.gis.db.backends.postgis',
        'NAME': os.getenv('POSTGRES_DB', 'delivery_db'),
        'USER': os.getenv('POSTGRES_USER', 'delivery_user'),
        'PASSWORD': os.getenv('POSTGRES_PASSWORD', 'delivery_pass_dev'),
        'HOST': os.getenv('POSTGRES_HOST', 'db'),          # Cambio: usa variable de entorno
        'PORT': os.getenv('PGBOUNCER_PORT', '6432'),
        'DISABLE_SERVER_SIDE_CURSORS': True,
        'PREPARE_THRESHOLD': None,
    },
    'direct': {
        'ENGINE': 'django.contrib.gis.db.backends.postgis',
        'NAME': os.getenv('POSTGRES_DB', 'delivery_db'),
        'USER': os.getenv('POSTGRES_USER', 'delivery_user'),
        'PASSWORD': os.getenv('POSTGRES_PASSWORD', 'delivery_pass_dev'),
        'HOST': os.getenv('POSTGRES_HOST', 'db'),          # Cambio: misma variable
        'PORT': os.getenv('POSTGRES_PORT', '5432'),
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': f"redis://{os.getenv('REDIS_HOST', 'redis')}:{os.getenv('REDIS_PORT', '6379')}/1",
    }
}
# Localización
LANGUAGE_CODE = 'es-bo'
TIME_ZONE = 'America/La_Paz'
USE_I18N = True
USE_TZ = True

# Archivos Estáticos
STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'

# Configuración MinIO (S3 Compatible)
AWS_ACCESS_KEY_ID = os.getenv('MINIO_ROOT_USER', 'minio_admin')
AWS_SECRET_ACCESS_KEY = os.getenv('MINIO_ROOT_PASSWORD', 'minio_pass_dev')
AWS_STORAGE_BUCKET_NAME = os.getenv('MINIO_STORAGE_BUCKET_NAME', 'delivery-media')
AWS_S3_ENDPOINT_URL = f"http://{os.getenv('MINIO_HOST', 'minio')}:{os.getenv('MINIO_PORT', '9000')}"
AWS_S3_FILE_OVERWRITE = False
# CORS
CORS_ALLOW_ALL_ORIGINS = DEBUG

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'