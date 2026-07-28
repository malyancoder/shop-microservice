import os
from celery import Celery

# تنظیم پروژه جنگو برای سلری
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

app = Celery('config')

# خواندن تنظیمات سلری از فایل settings.py
app.config_from_object('django.conf:settings', namespace='CELERY')

# شناسایی خودکار کارهای پس‌زمینه (Tasks)
app.autodiscover_tasks()

@app.task(bind=True)
def debug_task(self):
    print(f'Request: {self.request!r}')
