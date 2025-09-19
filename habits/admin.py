from django.contrib import admin
from .models import Habits, HabitCompletion

admin.site.register(Habits)
admin.site.register(HabitCompletion)
