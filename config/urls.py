from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('apps.accounts.urls')),
    path('project/', include('apps.project.urls')),
    path('task/', include('apps.task.urls')),
    path('comment/', include('apps.comment.urls')),
]
