from django.core.management.base import BaseCommand

from shop.models import Customer


class Command(BaseCommand):
    help = "Fill email_normalized for every customer."

    def handle(self, *args, **options):
        for customer in Customer.objects.all():
            customer.email_normalized = customer.email.strip().lower()
            customer.save()
