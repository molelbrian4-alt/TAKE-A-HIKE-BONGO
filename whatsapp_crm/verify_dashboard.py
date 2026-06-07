import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE','whatsapp_crm.settings')
import django
django.setup()
from django.test import Client
from django.conf import settings
# Ensure test client host is allowed
if hasattr(settings, 'ALLOWED_HOSTS') and 'testserver' not in settings.ALLOWED_HOSTS:
    try:
        settings.ALLOWED_HOSTS += ['testserver']
    except Exception:
        pass
c = Client()
if c.login(username='brian', password='12345678'):
    r = c.get('/dashboard/')
    print('GET /dashboard/ =>', r.status_code)
    if r.status_code == 200:
        print('Dashboard accessible (200).')
    else:
        print('Dashboard returned status:', r.status_code)
else:
    print('Login failed for brian')
