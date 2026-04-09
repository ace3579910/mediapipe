import os


basedir = os.path.abspath(os.path.dirname(__file__))

VIDEO_DIR = os.path.join(basedir, "videos")

if not os.path.exists(VIDEO_DIR):
    os.makedirs(VIDEO_DIR, exist_ok=True)


def _env_flag(name, default=False):
    value = os.environ.get(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY") or "gizli_anahtar"
    # ek ayarlar (DB URI vb.)
    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(
        basedir, "sign-language-recognition.sqlite"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    CELERY_TASK_ALWAYS_EAGER = _env_flag(
        "CELERY_TASK_ALWAYS_EAGER",
        default=not (
            os.environ.get("CELERY_BROKER_URL") or os.environ.get("REDIS_URL")
        ),
    )
    CELERY_BROKER_URL = os.environ.get("CELERY_BROKER_URL") or os.environ.get(
        "REDIS_URL", "memory://" if CELERY_TASK_ALWAYS_EAGER else "redis://localhost:6379/0"
    )
    CELERY_RESULT_BACKEND = os.environ.get(
        "CELERY_RESULT_BACKEND",
        "cache+memory://" if CELERY_TASK_ALWAYS_EAGER else CELERY_BROKER_URL,
    )
    CELERY_TASK_STORE_EAGER_RESULT = _env_flag(
        "CELERY_TASK_STORE_EAGER_RESULT", CELERY_TASK_ALWAYS_EAGER
    )
