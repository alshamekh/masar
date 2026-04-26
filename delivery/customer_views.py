from django.shortcuts import render, redirect, get_object_or_404
from .models import Customer

def customer_list(request):
    customers = Customer.objects.all().order_by("-id")
    return render(request, "customers/list.html", {"customers": customers})

def customer_add(request):
    if request.method == "POST":
        name = request.POST.get("name")
        phone = request.POST.get("phone")

        if name:
            Customer.objects.create(name=name, phone=phone)

        return redirect("customer_list")

    return render(request, "customers/add.html")

def customer_edit(request, id):
    customer = get_object_or_404(Customer, id=id)

    if request.method == "POST":
        customer.name = request.POST.get("name")
        customer.phone = request.POST.get("phone")
        customer.save()
        return redirect("customer_list")

    return render(request, "customers/edit.html", {"c": customer})

def customer_delete(request, id):
    customer = get_object_or_404(Customer, id=id)
    customer.delete()
    return redirect("customer_list")
