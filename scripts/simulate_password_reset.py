import os
import django

# Force console email backend so we don't rely on external SMTP during this test
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mediaHub.settings')
os.environ['EMAIL_BACKEND'] = 'django.core.mail.backends.console.EmailBackend'

django.setup()

from django.test import Client
from django.contrib.auth import get_user_model

User = get_user_model()
email = 'test-reset@example.com'
username = 'testreset'

if not User.objects.filter(email=email).exists():
    User.objects.create_user(username=username, email=email, password='testpass123')

c = Client()
resp = c.post('/accounts/password-reset/', {'email': email}, follow=True)

print('\n--- RESPONSE INFO ---')
print('status_code:', resp.status_code)
print('redirect_chain:', resp.redirect_chain)
print('templates:', [t.name for t in resp.templates])
print('response snippet:', resp.content.decode()[:500])
print('\nIf an email was sent, its content should appear above (console backend prints it).')
