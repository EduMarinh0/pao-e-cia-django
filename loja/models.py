from django.db import models

class Product(models.Model):
    CATEGORIES = [
        ("Pães", "Pães"),
        ("Bolos", "Bolos"),
        ("Salgados", "Salgados"),
        ("Bebidas", "Bebidas"),
    ]
    name = models.CharField("nome", max_length=100)
    description = models.TextField("descrição", blank=True)
    category = models.CharField("categoria", max_length=30, choices=CATEGORIES)
    price = models.DecimalField("preço", max_digits=8, decimal_places=2)
    available = models.BooleanField("disponível", default=True)

    class Meta:
        ordering = ["category", "name"]
        verbose_name = "produto"
        verbose_name_plural = "produtos"

    def __str__(self):
        return self.name


class Order(models.Model):
    STATUS = [
        ("Recebido", "Recebido"),
        ("Em preparo", "Em preparo"),
        ("Pronto", "Pronto"),
        ("Finalizado", "Finalizado"),
    ]
    customer_name = models.CharField("nome do cliente", max_length=100)
    phone = models.CharField("telefone", max_length=25)
    fulfillment = models.CharField("entrega ou retirada", max_length=20)
    address = models.CharField("endereço", max_length=200, blank=True)
    created_at = models.DateTimeField("criado em", auto_now_add=True)
    status = models.CharField("situação", max_length=20, choices=STATUS, default="Recebido")

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "pedido"
        verbose_name_plural = "pedidos"

    def __str__(self):
        return f"Pedido #{self.pk} - {self.customer_name}"

    @property
    def total(self):
        return sum(item.subtotal for item in self.items.all())


class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name="items", on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField("quantidade", default=1)
    unit_price = models.DecimalField("preço unitário", max_digits=8, decimal_places=2)

    @property
    def subtotal(self):
        return self.quantity * self.unit_price
