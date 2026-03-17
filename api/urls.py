from django.urls import path
from .views import create_task, get_tasks, ai_insight

urlpatterns = [
    path('task/', create_task),
    path('tasks/', get_tasks),
    path('insight/', ai_insight),
]