from django.db import migrations, models


SERVICES = [
    ("Hair Dressing", "Relaxers, curly perm, colouring, keratin treatment, cut and style.", "images/hair-dressing.jpg"),
    ("Hair Extensions", "Wig making, sew-ins, wig installation, braiding, men's toupees and alopecia weaves.", "images/hair-extension.jpg"),
    ("Nails", "Gel manicure and pedicure, nail extensions and more.", "images/nails.jpg"),
    ("Natural Hair", "Silk press, twist out, treatments, sisterlocks and dreadlocks.", "images/natural-hair.jpg"),
    ("Bridal Package", "Hair put-ups, nails and makeup, plus a grooms package.", "images/bridal-package.jpg"),
    ("Therapeutic Massage", "Relax and recharge with a full body therapeutic massage.", "images/massage.jpg"),
    ("Barbering", "Professional cuts and grooming at our Barberking Barbershop.", "images/barbering.jpg"),
]


def seed_services(apps, schema_editor):
    Service = apps.get_model("salon", "Service")
    for order, (name, description, image) in enumerate(SERVICES):
        Service.objects.get_or_create(
            name=name,
            defaults={"description": description, "image": image, "sort_order": order},
        )


class Migration(migrations.Migration):
    dependencies = [("salon", "0002_appointmentrequest")]

    operations = [
        migrations.CreateModel(
            name="Service",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=100, unique=True)),
                ("description", models.TextField()),
                ("image", models.CharField(blank=True, help_text="Image URL or static path such as images/hair-dressing.jpg", max_length=500)),
                ("sort_order", models.PositiveIntegerField(default=0)),
                ("is_active", models.BooleanField(default=True)),
            ],
            options={"ordering": ("sort_order", "name")},
        ),
        migrations.RunPython(seed_services, migrations.RunPython.noop),
    ]
