from django.shortcuts import render, get_object_or_404
from .models import Car, Sale

def car_list(request):
    cars = Car.objects.all()
    return render(request, 'cars/list.html', {'cars': cars})

def car_detail(request, pk):
    car = get_object_or_404(Car, pk=pk)
    return render(request, 'cars/detail.html', {'car': car})

def car_sales(request, pk):
    car = get_object_or_404(Car, pk=pk)
    sales = Sale.objects.filter(car=car)
    return render(request, 'cars/sales.html', {'car': car, 'sales': sales})
