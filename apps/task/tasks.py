from celery import shared_task
from django.utils import timezone
from datetime import timedelta

from apps.task.models import Task


@shared_task
def check_upcoming_deadlines():
    now = timezone.now().date()
    upcoming = Task.objects.filter(
        deadline__gte=now,
        deadline__lte=now + timedelta(days=3),
    ).exclude(status='Done')

    for task in upcoming:
        # bu yerda send_mail yoki boshqa notification logikasi bo'ladi
        print(f'Eslatma: "{task.title}" tasklining muddati yaqinlashmoqda — {task.deadline}')

    return f'{upcoming.count()} ta task tekshirildi'