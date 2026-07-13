from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings


@shared_task(bind=True, max_retries=3, default_retry_delay=10)
def send_otp_email(self, email, otp_code):
    try:
        send_mail(
            subject='TaskFlow — tasdiqlash kodi',
            message=f'Sizning OTP kodingiz: {otp_code}. Kod 5 daqiqa amal qiladi.',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[email],
            fail_silently=False,
        )
    except Exception as exc:
        raise self.retry(exc=exc)