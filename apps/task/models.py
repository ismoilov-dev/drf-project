from django.db import models
from apps.project.models import Project
from apps.accounts.models import CustomUser

class Task(models.Model):
    STATUS_CHOICES = (
        ('Todo', 'Todo'),
        ('Doing', 'Doing'),
        ('Done', 'Done')
    )
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    title = models.CharField(max_length=50)
    description = models.TextField()
    assigned_to = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Todo')
    deadline = models.DateTimeField(auto_now_add=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title