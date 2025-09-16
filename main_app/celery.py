from celery import Celery

from main_app.core.config import settings

"""
Celery configuration and setup module.
Initializes Celery app with broker connection and autodiscovers tasks.
"""

app = Celery(
    settings.APP_NAME,
    broker=settings.CELERY_BROKER_URL,
)

app.autodiscover_tasks(['main_app.tasks'])

"""
Configuration details:
* Initializes Celery app with application name
* Connects to broker specified in settings
* Automatically discovers tasks in specified package
"""
