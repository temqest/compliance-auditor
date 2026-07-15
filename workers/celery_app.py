from celery import Celery
from config.settings import settings

celery_app = Celery(
    "compliance_auditor",
    broker=settings.redis_url,
    backend=settings.redis_url,
    include=["workers.tasks"]
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
)
