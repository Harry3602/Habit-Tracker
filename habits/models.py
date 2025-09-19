from django.db import models
from django.conf import settings

class Habits(models.Model):
    frequency = [
        ('daily', 'Daily'),
        ('weekly', 'Weekly'),
        ('custom', 'Custom'),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    recurrence = models.CharField(max_length=20, choices=frequency, default='daily')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class HabitCompletion(models.Model):
    habit = models.ForeignKey(Habits, on_delete = models.CASCADE)
    date_completed = models.DateField()

    class Meta:
        unique_together = ('habit', 'date_completed')

    def __str__(self):
        return f"{self.habit.name} on {self.date_completed}"