from django.core.management.base import BaseCommand
from products.models import Product


class Command(BaseCommand):
    help = "Seed sample cassava products"

    def handle(self, *args, **options):
        sample = [
            dict(name="Fresh Cassava Tubers", variety="TME 419", unit="bag",
                 price=18000, min_order_qty=1,
                 description="Freshly harvested tubers, sold by the 50kg bag."),
            dict(name="Peeled & Washed Cassava", variety="Yellow Root", unit="kg",
                 price=450, min_order_qty=25,
                 description="Peeled and washed, ready for garri or fufu processing."),
            dict(name="Cassava Bundle (Market Pack)", variety="Local mix", unit="tuber",
                 price=2500, min_order_qty=5,
                 description="Small bundles of whole tubers, ideal for households."),
            dict(name="Industrial Cassava Lot", variety="TMS 30572", unit="bag",
                 price=16500, min_order_qty=10,
                 description="Bulk pricing for processors and large kitchens — minimum 10 bags."),
        ]
        for data in sample:
            obj, created = Product.objects.get_or_create(name=data["name"], defaults=data)
            self.stdout.write(self.style.SUCCESS(f"{'Created' if created else 'Exists'}: {obj.name}"))
