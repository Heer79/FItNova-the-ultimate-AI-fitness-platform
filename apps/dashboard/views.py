from django.shortcuts import render
from apps.workouts.models import Workout
from apps.nutrition.models import Meal
from django.db.models import Sum
from itertools import chain
from operator import attrgetter
from django.utils import timezone
from datetime import timedelta
import json

def index(request):
    if not request.user.is_authenticated:
        return render(request, 'landing.html')
        
    workouts = Workout.objects.filter(user=request.user).order_by('-date')[:5]
    meals = Meal.objects.filter(user=request.user).order_by('-date')[:5]
    
    recent_activity = sorted(
        chain(workouts, meals),
        key=attrgetter('date'),
        reverse=True
    )[:5]
    
    total_calories_burned = Workout.objects.filter(user=request.user).aggregate(Sum('calories_burned'))['calories_burned__sum'] or 0
    total_duration = Workout.objects.filter(user=request.user).aggregate(Sum('duration_minutes'))['duration_minutes__sum'] or 0
    total_workouts = Workout.objects.filter(user=request.user).count()
    
    total_calories_eaten = Meal.objects.filter(user=request.user).aggregate(Sum('calories'))['calories__sum'] or 0
    
    # Calculate Last 7 Days for Chart
    today = timezone.now().date()
    dates = [(today - timedelta(days=i)) for i in range(6, -1, -1)]
    
    chart_labels = [d.strftime('%a') for d in dates]
    chart_burned = []
    chart_eaten = []
    
    for d in dates:
        b = Workout.objects.filter(user=request.user, date=d).aggregate(Sum('calories_burned'))['calories_burned__sum'] or 0
        e = Meal.objects.filter(user=request.user, date=d).aggregate(Sum('calories'))['calories__sum'] or 0
        chart_burned.append(b)
        chart_eaten.append(e)
    
    context = {
        'recent_activity': recent_activity,
        'total_calories_burned': total_calories_burned,
        'total_duration': total_duration,
        'total_workouts': total_workouts,
        'total_calories_eaten': total_calories_eaten,
        'chart_labels': json.dumps(chart_labels),
        'chart_burned': json.dumps(chart_burned),
        'chart_eaten': json.dumps(chart_eaten),
    }
    return render(request, 'dashboard/index.html', context)
