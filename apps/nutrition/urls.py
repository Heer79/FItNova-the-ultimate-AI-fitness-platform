from django.urls import path
from . import views

app_name = 'nutrition'

urlpatterns = [
    path('', views.meal_list, name='list'),
    path('delete/<int:pk>/', views.meal_delete, name='delete'),
]
