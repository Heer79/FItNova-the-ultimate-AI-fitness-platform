from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Workout

@login_required(login_url='/accounts/login/')
def workout_list(request):
    if request.method == 'POST':
        Workout.objects.create(
            user=request.user,
            workout_type=request.POST.get('workout_type'),
            duration_minutes=request.POST.get('duration_minutes'),
            calories_burned=request.POST.get('calories_burned')
        )
        return redirect('workouts:list')
    
    workouts = Workout.objects.filter(user=request.user).order_by('-date')
    return render(request, 'workouts/list.html', {'workouts': workouts})

@login_required(login_url='/accounts/login/')
def workout_delete(request, pk):
    workout = get_object_or_404(Workout, pk=pk, user=request.user)
    if request.method == 'POST':
        workout.delete()
    return redirect('workouts:list')
