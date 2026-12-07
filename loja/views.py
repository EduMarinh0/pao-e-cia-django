from decimal import Decimal
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .models import Product, Order, OrderItem

def home(request):
    featured = Product.objects.filter(available=True)[:4]
    return render(request, "loja/home.html", {"featured": featured})

def products(request):
    category = request.GET.get("categoria", "")
    items = Product.objects.filter(available=True)
    if category:
        items = items.filter(category=category)
    categories = Product.CATEGORIES
    return render(request, "loja/products.html", {"products": items, "categories": categories, "selected": category})

def cart_data(request):
    cart = request.session.get("cart", {})
    products_by_id = {str(p.id): p for p in Product.objects.filter(id__in=cart.keys(), available=True)}
    rows, total = [], Decimal("0.00")
    for product_id, quantity in cart.items():
        product = products_by_id.get(str(product_id))
        if product:
            subtotal = product.price * quantity
            rows.append({"product": product, "quantity": quantity, "subtotal": subtotal})
            total += subtotal
    return rows, total

def cart(request):
    rows, total = cart_data(request)
    return render(request, "loja/cart.html", {"rows": rows, "total": total})

@require_POST
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id, available=True)
    cart = request.session.get("cart", {})
    key = str(product.id)
    cart[key] = cart.get(key, 0) + 1
    request.session["cart"] = cart
    messages.success(request, f"{product.name} foi adicionado ao carrinho.")
    return redirect(request.META.get("HTTP_REFERER", "products"))

@require_POST
def remove_from_cart(request, product_id):
    cart = request.session.get("cart", {})
    cart.pop(str(product_id), None)
    request.session["cart"] = cart
    return redirect("cart")

def checkout(request):
    rows, total = cart_data(request)
    if not rows:
        messages.info(request, "Adicione produtos antes de finalizar o pedido.")
        return redirect("products")
    if request.method == "POST":
        name = request.POST.get("customer_name", "").strip()
        phone = request.POST.get("phone", "").strip()
        fulfillment = request.POST.get("fulfillment", "Retirada")
        address = request.POST.get("address", "").strip()
        if not name or not phone or fulfillment not in ["Retirada", "Entrega"]:
            messages.error(request, "Preencha os campos obrigatórios.")
            return render(request, "loja/checkout.html", {"rows": rows, "total": total})
        if fulfillment == "Entrega" and not address:
            messages.error(request, "Informe o endereço para entrega.")
            return render(request, "loja/checkout.html", {"rows": rows, "total": total})
        order = Order.objects.create(customer_name=name, phone=phone, fulfillment=fulfillment, address=address)
        for row in rows:
            OrderItem.objects.create(order=order, product=row["product"], quantity=row["quantity"], unit_price=row["product"].price)
        request.session["cart"] = {}
        return redirect("order_success", order_id=order.id)
    return render(request, "loja/checkout.html", {"rows": rows, "total": total})

def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, "loja/order_success.html", {"order": order})
