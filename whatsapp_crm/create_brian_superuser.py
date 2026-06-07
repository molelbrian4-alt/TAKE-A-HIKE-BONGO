import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'whatsapp_crm.settings')
import django
django.setup()
from django.contrib.auth import get_user_model
User = get_user_model()
username = 'brian'
password = '12345678'
email = 'brian@example.com'
if User.objects.filter(username=username).exists():
    print(f"User '{username}' already exists")
else:
    User.objects.create_superuser(username=username, email=email, password=password)
    print(f"Superuser '{username}' created with password '{password}'")
