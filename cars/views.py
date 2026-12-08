
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.shortcuts import render, redirect, get_object_or_404
from .models import Car
from .forms import CarForm
from django.db import models

@login_required
@login_required
def car_list(request):
    query = request.GET.get('q', '')
    sort = request.GET.get('sort', '')

    cars = Car.objects.all()

    if query:
        cars = cars.filter(
            models.Q(brand__icontains=query) |
            models.Q(model__icontains=query)
        )

    if sort == 'cheap':
        cars = cars.order_by('price')
    elif sort == 'expensive':
        cars = cars.order_by('-price')
    elif sort == 'new':
        cars = cars.order_by('-year')
    else:
        cars = cars.order_by('-id')

    return render(request, 'cars/car_list.html', {
        'cars': cars,
        'query': query,
        'sort': sort,
    })

@login_required
def car_add(request):
    if request.method == 'POST':
        form = CarForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('car_list')
    else:
        form = CarForm()

    return render(request, 'cars/car_form.html', {'form': form})


@login_required
def car_edit(request, pk):
    car = get_object_or_404(Car, pk=pk)

    if request.method == 'POST':
        form = CarForm(request.POST, request.FILES, instance=car)
        if form.is_valid():
            form.save()
            return redirect('car_list')
    else:
        form = CarForm(instance=car)

    return render(request, 'cars/car_form.html', {
        'form': form,
        'edit': True
    })

@login_required
def car_delete(request, pk):
    car = get_object_or_404(Car, pk=pk)

    if request.method == 'POST':
        car.delete()

    return redirect('car_list')


@login_required
def dashboard(request):
    cars = Car.objects.all()

    total_cars = cars.count()
    total_brands = cars.values('brand').distinct().count()
    total_value = sum(car.price for car in cars)

    brand_stats = (
        cars.values('brand')
        .annotate(count=models.Count('id'))
        .order_by('-count')
    )

    return render(request, 'cars/dashboard.html', {
        'total_cars': total_cars,
        'total_brands': total_brands,
        'total_value': total_value,
        'brand_stats': list(brand_stats),
    })

@login_required
def car_detail(request, pk):
    car = get_object_or_404(Car, pk=pk)
    return render(request, 'cars/car_detail.html', {'car': car})


