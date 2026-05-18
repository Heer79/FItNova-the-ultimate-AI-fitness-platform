from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Goal

@login_required(login_url='/accounts/login/')
def goal_list(request):
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'create':
            Goal.objects.create(
                user=request.user,
                title=request.POST.get('title'),
                target_value=request.POST.get('target_value'),
                unit=request.POST.get('unit'),
                deadline=request.POST.get('deadline') or None
            )
        elif action == 'update':
            goal_id = request.POST.get('goal_id')
            goal = Goal.objects.get(id=goal_id, user=request.user)
            goal.current_value = request.POST.get('current_value')
            if float(goal.current_value) >= goal.target_value:
                goal.is_completed = True
            goal.save()
        elif action == 'delete':
            goal_id = request.POST.get('goal_id')
            Goal.objects.filter(id=goal_id, user=request.user).delete()
            
        return redirect('goals:list')
    
    goals = Goal.objects.filter(user=request.user).order_by('is_completed', 'deadline')
    return render(request, 'goals/list.html', {'goals': goals})
