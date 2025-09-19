from django.shortcuts import render
from rest_framework import viewsets
from .models import Habits, HabitCompletion
from .serializers import HabitsSerializer, HabitCompletionSerializer
from rest_framework.permissions import IsAuthenticated

class HabitsViewSet(viewsets.ModelViewSet):
    serializer_class = HabitsSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Habits.objects.filter(user=self.request.user).order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class HabitCompletionViewSet(viewsets.ModelViewSet):
    serializer_class = HabitCompletionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return HabitCompletion.objects.filter(habit__user=self.request.user).order_by('-date_completed')
    