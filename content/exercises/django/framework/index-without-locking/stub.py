from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("shop", "0041_order_status")]

    operations = [
        migrations.AddIndex(
            model_name="order",
            index=models.Index(fields=["customer", "-ordered_at"], name="order_customer_recent"),
        ),
    ]
