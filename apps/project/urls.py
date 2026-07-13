from django.urls import path
from .views import *

urlpatterns = [
    path('project/', ProjectListView.as_view()),
    path('project/<int:pk>/', ProjectAction.as_view())
]
