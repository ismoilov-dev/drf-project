from django.db import models
from apps.accounts.models import CustomUser

class Project(models.Model):
    STATUS_CHOICE = (
        ('Planning', 'Planning'),
        ('Active', 'Active'),
        ('Completed', 'Completed')
    )
    title = models.CharField(max_length=50)
    description = models.TextField()
    owner = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    members = models.ManyToManyField(CustomUser, related_name='project_members')
    deadline = models.DateTimeField(auto_now_add=False)
    status = models.CharField(max_length=50, choices=STATUS_CHOICE, default='Planning')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    
