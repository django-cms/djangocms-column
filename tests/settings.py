SECRET_KEY = 'column-form-tests'
DATABASES = {'default': {'ENGINE': 'django.db.backends.sqlite3', 'NAME': ':memory:'}}
INSTALLED_APPS = [
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.sites',
    'django.contrib.messages',
    'django.contrib.admin',
    'cms',
    'menus',
    'sekizai',
    'treebeard',
    'djangocms_column',
]
MIDDLEWARE = [
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
]
TEMPLATES = [{
    'BACKEND': 'django.template.backends.django.DjangoTemplates',
    'APP_DIRS': True,
    'OPTIONS': {'context_processors': [
        'django.template.context_processors.request',
        'django.contrib.auth.context_processors.auth',
        'django.contrib.messages.context_processors.messages',
        'cms.context_processors.cms_settings',
        'sekizai.context_processors.sekizai',
    ]},
}]
CMS_TEMPLATES = [('base.html', 'Base')]
ROOT_URLCONF = 'tests.urls'
SITE_ID = 1
USE_TZ = True
DEFAULT_AUTO_FIELD = 'django.db.models.AutoField'
