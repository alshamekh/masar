from django.shortcuts import render, redirect
from django.utils.timezone import now
from .models import Delivery, Customer
from cars.models import Car

def delivery_list(request):
    deliveries = Delivery.objects.select_related("car","customer").order_by("-id")
    return render(request, "delivery/list.html", {"deliveries": deliveries})

def delivery_add(request):
    cars = Car.objects.all()
    customers = Customer.objects.all()

    if request.method == "POST":
        car_id = request.POST.get("car")
        customer_id = request.POST.get("customer")
        new_customer = request.POST.get("new_customer")
        invoice = request.POST.get("invoice")

        customer = None

        if new_customer:
            customer = Customer.objects.create(name=new_customer)
        elif customer_id:
            customer = Customer.objects.get(id=customer_id)

        Delivery.objects.create(
            car_id=car_id,
            customer=customer,
            invoice_number=invoice,
            status="delivered",
            delivered_at=now()
        )

        return redirect("delivery_list")

    return render(request, "delivery/add.html", {
        "cars": cars,
        "customers": customers
    })
