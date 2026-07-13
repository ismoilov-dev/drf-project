from celery import shared_task
from django.conf import settings
from django.core.mail import send_mail
from django.utils import timezone
from datetime import timedelta

from apps.task.models import Task


@shared_task
def check_upcoming_deadlines():
    now = timezone.now()
    upcoming = Task.objects.filter(
        deadline__gte=now,
        deadline__lte=now + timedelta(days=3),
    ).exclude(status='Done')

    for task in upcoming:
        send_mail(
            subject='Task muddati yaqinlashmoqda',
            message=(
                f'Eslatma: "{task.title}" taskining muddati '
                f'yaqinlashmoqda: {task.deadline}'
            ),
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[task.assigned_to.email],
            fail_silently=True,
        )

    return f'{upcoming.count()} ta task tekshirildi'
