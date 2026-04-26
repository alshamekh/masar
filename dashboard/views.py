from django.shortcuts import render, redirect, get_object_or_404
from cars.models import Car
from branches.models import Branch
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

@login_required
def dashboard_home(request):
    return render(request, 'core/dashboard.html', {
        'cars_count': Car.objects.count(),
        'branches_count': Branch.objects.count(),
        'users_count': User.objects.count(),
    })

@login_required
def cars_list(request):
    cars = Car.objects.all()
    return render(request, 'dashboard/cars.html', {'cars': cars})

@login_required
def users_list(request):
    users = User.objects.all()
    return render(request, 'dashboard/users.html', {'users': users})
