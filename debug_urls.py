# debug_urls.py
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'learning_log.settings')
django.setup()

from django.urls import reverse

urls_to_test = [
    'users:login',
    'users:logout', 
    'learning_logs:index',
    'learning_logs:topics',
]

for url_name in urls_to_test:
    try:
        url = reverse(url_name)
        print(f"✓ {url_name}: {url}")
    except Exception as e:
        print(f"✗ {url_name}: ERROR - {e}")
