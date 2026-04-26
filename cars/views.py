from django import forms
from django.shortcuts import render, redirect, get_object_or_404
from .models import Car

class CarForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = [
            'vin',
            'brand',
            'model',
            'year',
            'color',
            'price',
            'mileage',
            'branch',
            'zone',
            'status',
            'sale_type',
            'notes',
            'image',
        ]

def home(request):    q = request.GET.get('q','')    status = request.GET.get('status','')    cars = Car.objects.all().order_by('-id')    if q:        from django.db.models import Q        cars = cars.filter(Q(brand__icontains=q)|Q(model__icontains=q)|Q(vin__icontains=q)|Q(plate_number__icontains=q))    if status:        cars = cars.filter(status=status)    return render(request,'core/cars.html',{'cars':cars,'q':q,'current_status':status,'status_choices':Car.STATUS_CHOICES})
    return render(request, 'cars/detail.html', {'car': car})

def add_car(request):
    if request.method == 'POST':
        form = CarForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = CarForm()
    return render(request, 'cars/add.html', {'form': form})
