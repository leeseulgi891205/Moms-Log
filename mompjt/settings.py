from pathlib import Path
import os

# ==================== ?„ë¡œ?íŠ¸ ê¸°ë³¸ ê²½ë¡œ ?¤ì • ====================
BASE_DIR = Path(__file__).resolve().parent.parent  # ?„ë¡œ?íŠ¸ ë£¨íŠ¸ ?”ë ‰? ë¦¬


# ==================== ë³´ì•ˆ ?¤ì • ====================
SECRET_KEY = os.getenv('DJANGO_SECRET_KEY', 'django-insecure-change-me')  # SECRET KEY (?´ì˜?˜ê²½?ì„œ??ë³€ê²??„ìˆ˜)
DEBUG = True  # ê°œë°œ ëª¨ë“œ (?´ì˜?˜ê²½?ì„œ??Falseë¡?ë³€ê²?
ALLOWED_HOSTS = []  # ?ˆìš©???¸ìŠ¤?¸ëª… (?´ì˜?˜ê²½?ì„œ ?¤ì • ?„ìš”)


# ==================== Django ???±ë¡ ====================
INSTALLED_APPS = [
    # Django ê¸°ë³¸ ??
    'django.contrib.admin',         # ê´€ë¦¬ì ?˜ì´ì§€
    'django.contrib.auth',          # ?¸ì¦ ?œìŠ¤??
    'django.contrib.contenttypes',  # ìº”í…ì¸??€??
    'django.contrib.sessions',      # ?¸ì…˜ ê´€ë¦?
    'django.contrib.messages',      # ë©”ì‹œì§€ ?œìŠ¤??
    'django.contrib.staticfiles',   # ?•ì  ?Œì¼ ê´€ë¦?
    'django.contrib.humanize',      # ?œí”Œë¦??„í„° (?«ì ?¬ë§¤????
    
    # ì»¤ìŠ¤????
    'main',        # ë©”ì¸ ?˜ì´ì§€
    'accounts',    # ?Œì› ?¸ì¦
    'map',         # ì§€??ê¸°ëŠ¥
    'board',       # ê²Œì‹œ??(ê³µì?, ?ìœ ê²Œì‹œ?? ë²¼ë£©?œì¥, ?“ê?)
    'chatbot',     # ì±—ë´‡
    'quests',                       # ï¿½ì—?¤íŠ¸ ??
    'recipes',                       # ?ˆì‹œ????
    'chat.apps.ChatConfig',         # ??26-01-02 ì¶”ê?: ?¤ì‹œê°?ì±„íŒ… ??(AppConfig ê²½ë¡œë¡??±ë¡?´ì•¼ Djangoê°€ ?¸ì‹)
]

# ==================== Django Channels ?¤ì • ====================
# ??26-01-02 ì¤‘ìš” ì£¼ì˜?¬í•­:
# 'daphne'??Django ?±ì´ ?„ë‹ˆ??ASGI ?œë²„?…ë‹ˆ??
# INSTALLED_APPS???±ë¡?˜ë©´ runserverê°€ ?¤íŒ¨?©ë‹ˆ??
# ?€???¤ìŒê³?ê°™ì´ ?¬ìš©?©ë‹ˆ??
#   - ê°œë°œ ?œë²„: python manage.py runserver (WSGI, ?¼ë°˜ HTTPë§?ì§€??
#   - WebSocket: daphne -b 0.0.0.0 -p 8000 mompjt.asgi:application

# ==================== ë¯¸ë“¤?¨ì–´ ?¤ì • ====================
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',         # ë³´ì•ˆ
    'django.contrib.sessions.middleware.SessionMiddleware',   # ?¸ì…˜
    'django.middleware.common.CommonMiddleware',              # ê³µí†µ
    'django.middleware.csrf.CsrfViewMiddleware',              # CSRF ë³´í˜¸
    'django.contrib.auth.middleware.AuthenticationMiddleware', # ?¸ì¦
    'django.contrib.messages.middleware.MessageMiddleware',   # ë©”ì‹œì§€
    'django.middleware.clickjacking.XFrameOptionsMiddleware', # ?´ë¦­?¬í‚¹ ë°©ì?
]

ROOT_URLCONF = 'mompjt.urls'  # ë©”ì¸ URL ?¤ì • ?Œì¼

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],  # ???±í›ˆ 1231ì¶”ê?
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                # ?±í›ˆ 1231 ì¶”ê?-------------------------------------------
                'quests.context_processors.today_quest',
                # ?±í›ˆ 1231 ì¶”ê?-------------------------------------------
            ],
        },
    },
]

# ==================== ASGI/WSGI ? í”Œë¦¬ì??´ì…˜ ?¤ì • ====================
# ASGI: Django Channels (WebSocket, ë¹„ë™ê¸?ì§€??
# WSGI: ê¸°ì¡´ WSGI ?œë²„ ?¸í™˜??
ASGI_APPLICATION = 'mompjt.asgi.application'  # ??26-01-02 ì¶”ê?: Daphne ?ëŠ” ?¤ë¥¸ ASGI ?œë²„?ì„œ ?¬ìš©
WSGI_APPLICATION = 'mompjt.wsgi.application'  # WSGI ? í”Œë¦¬ì??´ì…˜ (runserver?ì„œ ?¬ìš©)


# ==================== Django Channels ?¤ì • ====================
# ??26-01-02 ì¶”ê?: WebSocket ?µì‹ ???„í•œ ì±„ë„ ?ˆì´???¤ì •
CHANNEL_LAYERS = {
    'default': {
        'BACKEND': 'channels.layers.InMemoryChannelLayer'  # ê°œë°œ??in-memory
        # ?´ì˜ ?˜ê²½?ì„œ??Redis ?¬ìš© ê¶Œì¥:
        # 'BACKEND': 'channels_redis.core.RedisChannelLayer',
        # 'CONFIG': {
        #     'hosts': [('127.0.0.1', 6379)],
        # },
    }
}


# ==================== ?°ì´?°ë² ?´ìŠ¤ ?¤ì • ====================
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',  # SQLite ?¬ìš© (ê°œë°œ??
        'NAME': BASE_DIR / 'db.sqlite3',         # DB ?Œì¼ ?„ì¹˜
    }
}


# ==================== ë¹„ë?ë²ˆí˜¸ ê²€ì¦?ê·œì¹™ ====================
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


# ==================== êµ? œ??& ?œê°„?€ ?¤ì • ====================
LANGUAGE_CODE = 'ko-kr'    # ?œêµ­??
TIME_ZONE = 'Asia/Seoul'   # ?œêµ­ ?œê°„?€
USE_I18N = True            # ?¤êµ­??ì§€??
USE_TZ = True              # ?€?„ì¡´ ?¸ì‹


# ==================== ?•ì  ?Œì¼ (CSS, JS, Image) ?¤ì • ====================
STATIC_URL = 'static/'  # ?•ì  ?Œì¼ URL
STATIC_ROOT = BASE_DIR / 'staticfiles'  # collectstatic ê²°ê³¼ë¬??€??ê²½ë¡œ (?´ì˜?˜ê²½)
STATICFILES_DIRS = [    # ?„ë¡œ?íŠ¸ ë£¨íŠ¸??static ?´ë” ?¸ì‹
    BASE_DIR / 'static',
]

# ==================== ?¬ìš©???…ë¡œ???Œì¼ (Media) ?¤ì • ====================
MEDIA_URL = '/media/'           # ë¯¸ë””???Œì¼ URL
MEDIA_ROOT = BASE_DIR / 'media' # ë¯¸ë””???Œì¼ ?€??ê²½ë¡œ (?í’ˆ ?´ë?ì§€ ??

# ==================== ê¸°ë³¸ ?¤ì • ====================
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'  # ê¸°ë³¸ primary key ?€??
AUTH_USER_MODEL = 'accounts.User'  # ì»¤ìŠ¤???¬ìš©??ëª¨ë¸

# ==================== Google Generative AI (Gemini) ?¤ì • ====================
# ?˜ê²½ ë³€???ëŠ” ?¬ê¸°??API ?¤ë? ?¤ì •?˜ì„¸??
GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY', '')  # Google Gemini API ??
if not GOOGLE_API_KEY:
    print("? ï¸  ê²½ê³ : GOOGLE_API_KEYê°€ ?¤ì •?˜ì? ?Šì•˜?µë‹ˆ??")
    print("   ?˜ê²½ ë³€??GOOGLE_API_KEYë¥??¤ì •?˜ê±°??settings.py?ì„œ ì§ì ‘ ?…ë ¥?´ì£¼?¸ìš”.")

# ==================== ìºì‹± ?¤ì • (?±ëŠ¥ ìµœì ?? ====================
# Django ìºì‹œ ?„ë ˆ?„ì›Œ???¤ì •
# ë©”ëª¨ë¦?ìºì‹œë¥??¬ìš©?˜ì—¬ ?°ì´?°ë² ?´ìŠ¤ ì¿¼ë¦¬ ë¶€??ê°ì†Œ
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',  # ë¡œì»¬ ë©”ëª¨ë¦?ìºì‹œ (ê°œë°œ/?ŒìŠ¤?¸ìš©)
        'LOCATION': 'unique-snowflake',  # ìºì‹œ ?´ë¦„
        'OPTIONS': {
            'MAX_ENTRIES': 1000  # ìµœë? ?€????ª© ??
        },
        'TIMEOUT': 300  # ê¸°ë³¸ TTL: 5ë¶?
    }
    # ?´ì˜ ?˜ê²½?ì„œ??Redis ?¬ìš© ê¶Œì¥:
    # 'default': {
    #     'BACKEND': 'django_redis.cache.RedisCache',
    #     'LOCATION': 'redis://127.0.0.1:6379/1',
    #     'OPTIONS': {
    #         'CLIENT_CLASS': 'django_redis.client.DefaultClient',
    #     }
    # }
}

# ==================== ?´ë©”???¤ì • (Gmail SMTP) ====================
# EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'  # SMTP ë°±ì—”??
# EMAIL_HOST = 'smtp.gmail.com'                                  # Gmail SMTP ?œë²„
# EMAIL_PORT = 587                                               # SMTP ?¬íŠ¸
# EMAIL_USE_TLS = True                                           # TLS ?”í˜¸??
# EMAIL_HOST_USER = 'your-email@gmail.com'                       # ë°œì‹  ?´ë©”??(?˜ì • ?„ìš”)
# EMAIL_HOST_PASSWORD = 'your-app-password'                      # Gmail ??ë¹„ë?ë²ˆí˜¸ (?˜ì • ?„ìš”)
# DEFAULT_FROM_EMAIL = EMAIL_HOST_USER                           # ê¸°ë³¸ ë°œì‹ ??

# ==================== ?´ë©”???¤ì • (ê°œë°œ?? ì½˜ì†” ì¶œë ¥) ====================
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
DEFAULT_FROM_EMAIL = "no-reply@momslog.local"
