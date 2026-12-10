from django.core.management import BaseCommand
from app.models import Item


class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        expensive = Item.objects.expensive_items()
        cheap = Item.objects.cheap_items()

        self.stdout.write('expensive items:')

        for item in expensive:
            self.stdout.write(f"{item.name} - {item.price}")

        self.stdout.write('cheap items:')

        for item in cheap:
            self.stdout.write(f'{item.name} - {item.price}')

