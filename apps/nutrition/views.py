from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Meal

@login_required(login_url='/accounts/login/')
def meal_list(request):
    if request.method == 'POST':
        Meal.objects.create(
            user=request.user,
            name=request.POST.get('name'),
            calories=request.POST.get('calories'),
            protein=request.POST.get('protein', 0) or 0,
            carbs=request.POST.get('carbs', 0) or 0,
            fat=request.POST.get('fat', 0) or 0,
        )
        return redirect('nutrition:list')
    
    meals = Meal.objects.filter(user=request.user).order_by('-date')
    return render(request, 'nutrition/list.html', {'meals': meals})

@login_required(login_url='/accounts/login/')
def meal_delete(request, pk):
    meal = get_object_or_404(Meal, pk=pk, user=request.user)
    if request.method == 'POST':
        meal.delete()
    return redirect('nutrition:list')
