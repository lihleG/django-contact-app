from pathlib import Path

# 🔹 Base directory
BASE_DIR = Path(__file__).resolve().parent.parent

# 🔹 Secret key (keep it secret in real projects!)
SECRET_KEY = 'django-insecure-your-secret-key-here'

# 🔹 Debug mode (set to True while developing)
DEBUG = True

# 🔹 Allowed hosts
ALLOWED_HOSTS = []

# 🔹 Installed apps
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'contacts',  # your app
]

# 🔹 Middleware
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# 🔹 URL configuration
ROOT_URLCONF = 'contactbook.urls'

# 🔹 Templates
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],  # you can add custom template folders here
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

# 🔹 WSGI
WSGI_APPLICATION = 'contactbook.wsgi.application'

# 🔹 Database (this is the missing part!)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',  # simple built-in database
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# 🔹 Password validation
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

# 🔹 Internationalization
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

# 🔹 Static files (CSS, JS, Images)
STATIC_URL = 'static/'

# 🔹 Default auto field
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
