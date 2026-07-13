from django.shortcuts import render
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from apps.accounts.models import CustomUser
from .serializers import TaskSeriaizers
from .models import Task


class TaskView(generics.ListCreateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSeriaizers
    permission_classes = [IsAuthenticated]

class TaskActionView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSeriaizers
    permission_classes = [IsAuthenticated]
