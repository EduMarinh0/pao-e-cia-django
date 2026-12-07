from django.core.management.base import BaseCommand
from loja.models import Product

class Command(BaseCommand):
    help = "Cria produtos de exemplo para a padaria"

    def handle(self, *args, **options):
        samples = [
            ("Pão francês", "Pão tradicional, preparado diariamente.", "Pães", "0.80"),
            ("Pão de queijo", "Porção individual, macio por dentro.", "Pães", "3.50"),
            ("Bolo de cenoura", "Fatia com cobertura de chocolate.", "Bolos", "7.00"),
            ("Sonho", "Doce recheado com creme.", "Bolos", "5.00"),
            ("Coxinha", "Salgado de frango.", "Salgados", "6.00"),
            ("Empada", "Empada de frango.", "Salgados", "5.50"),
            ("Café", "Café coado na hora.", "Bebidas", "3.00"),
            ("Suco natural", "Suco natural de laranja.", "Bebidas", "6.00"),
        ]
        for name, description, category, price in samples:
            Product.objects.get_or_create(name=name, defaults={
                "description": description, "category": category, "price": price, "available": True
            })
        self.stdout.write(self.style.SUCCESS("Produtos de exemplo cadastrados."))
