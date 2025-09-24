from django.shortcuts import render, get_object_or_404, redirect
from .models import Restaurant, Food

def restaurant_list(request):
    restaurants = Restaurant.objects.all()
    return render(request, 'restaurants/restaurant_list.html', {'restaurants': restaurants})

def restaurant_detail(request, pk):
    restaurant = get_object_or_404(Restaurant, pk=pk)
    foods = restaurant.foods.all()
    return render(request, 'restaurants/restaurant_detail.html', {'restaurant': restaurant, 'foods': foods})

def add_restaurant(request):
    if request.method == "POST":
        name = request.POST.get("name")
        location = request.POST.get("location")
        Restaurant.objects.create(name=name, location=location)
        return redirect("restaurant_list")
    return render(request, "restaurants/restaurant_form.html")

def add_food(request, pk):
    restaurant = get_object_or_404(Restaurant, pk=pk)
    if request.method == "POST":
        name = request.POST.get("name")
        price = request.POST.get("price")
        Food.objects.create(restaurant=restaurant, name=name, price=price)
        return redirect("restaurant_detail", pk=pk)
    return render(request, "restaurants/food_form.html", {"restaurant": restaurant})
