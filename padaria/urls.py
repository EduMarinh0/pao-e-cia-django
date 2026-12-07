from django.contrib import admin
from django.urls import path
from loja import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("produtos/", views.products, name="products"),
    path("carrinho/", views.cart, name="cart"),
    path("carrinho/adicionar/<int:product_id>/", views.add_to_cart, name="add_to_cart"),
    path("carrinho/remover/<int:product_id>/", views.remove_from_cart, name="remove_from_cart"),
    path("finalizar/", views.checkout, name="checkout"),
    path("pedido/<int:order_id>/", views.order_success, name="order_success"),
]
