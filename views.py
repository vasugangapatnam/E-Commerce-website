from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import CheckoutForm
from .models import Order, OrderItem, Product


def cart_count(request):
    return {"cart_count": sum(request.session.get("cart", {}).values())}


def cart_items(request):
    cart = request.session.get("cart", {})
    items = []
    for p in Product.objects.filter(pk__in=cart.keys()):
        qty = cart[str(p.pk)]
        items.append({"product": p, "quantity": qty, "subtotal": p.price * qty})
    return items, sum(i["subtotal"] for i in items)


def home(request):
    products = Product.objects.all()
    query = request.GET.get("q", "")
    category = request.GET.get("category", "")
    if query:
        products = products.filter(name__icontains=query)
    if category:
        products = products.filter(category=category)
    categories = Product.objects.values_list("category", flat=True).distinct().order_by("category")
    return render(request, "home.html", {
        "products": products, "categories": categories,
        "query": query, "selected": category,
    })


def product(request, pk):
    return render(request, "product.html", {"p": get_object_or_404(Product, pk=pk)})


@require_POST
def add_to_cart(request, pk):
    p = get_object_or_404(Product, pk=pk)
    cart = request.session.get("cart", {})
    cart[str(pk)] = cart.get(str(pk), 0) + 1
    request.session["cart"] = cart
    messages.success(request, f"{p.name} added to cart.")
    if request.POST.get("source") == "product":
        return redirect("product", pk=pk)
    return redirect("home")


@require_POST
def update_cart(request, pk):
    cart = request.session.get("cart", {})
    key = str(pk)
    if key in cart:
        action = request.POST.get("action")
        if action == "plus":
            cart[key] += 1
        elif action == "minus":
            cart[key] -= 1
        if action == "remove" or cart[key] < 1:
            del cart[key]
    request.session["cart"] = cart
    return redirect("cart")


def cart(request):
    items, total = cart_items(request)
    return render(request, "cart.html", {"items": items, "total": total})


@login_required
def checkout(request):
    items, total = cart_items(request)
    if not items:
        return redirect("cart")
    form = CheckoutForm(request.POST or None)
    if form.is_valid():
        order = Order.objects.create(user=request.user, total=total, **form.cleaned_data)
        for i in items:
            OrderItem.objects.create(order=order, name=i["product"].name,
                                     price=i["product"].price, quantity=i["quantity"])
        request.session["cart"] = {}
        messages.success(request, "Order placed successfully!")
        return redirect("orders")
    return render(request, "checkout.html", {"form": form, "total": total})


@login_required
def orders(request):
    mine = Order.objects.filter(user=request.user).order_by("-created").prefetch_related("items")
    return render(request, "orders.html", {"orders": mine})


def register(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        login(request, form.save())
        messages.success(request, "Account created.")
        return redirect("home")
    return render(request, "registration/register.html", {"form": form})
