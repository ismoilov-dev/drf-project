from django.urls import path
from .views import *

urlpatterns = [
    path('task/', TaskView.as_view()),
    path('task/<int:pk>/', TaskActionView.as_view())
]
