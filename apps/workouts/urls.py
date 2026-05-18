from django.urls import path
from . import views

app_name = 'workouts'

urlpatterns = [
    path('', views.workout_list, name='list'),
    path('delete/<int:pk>/', views.workout_delete, name='delete'),
]
