from django.core.management.base import BaseCommand
from django.db.models import Max
from django.db.models.functions import Lower, Trim

from shop.models import Customer


class Command(BaseCommand):
    help = "Fill email_normalized for every customer."

    def add_arguments(self, parser):
        parser.add_argument("--batch-size", type=int, default=5000)

    def handle(self, *args, batch_size, **options):
        max_pk = Customer.objects.aggregate(m=Max("pk"))["m"] or 0
        start = 0
        while start < max_pk:
            end = start + batch_size
            updated = Customer.objects.filter(
                pk__gt=start, pk__lte=end, email_normalized__isnull=True
            ).update(email_normalized=Lower(Trim("email")))
            self.stdout.write(f"pk {start + 1}-{end}: {updated} rows")
            start = end
