from django.db import migrations


def add_online_course(apps, schema_editor):
    packages = apps.get_model("school", "Package").objects.using(schema_editor.connection.alias)
    packages.update_or_create(
        name="Online cursus 6 weken",
        defaults={
            "price": "€ 59,95",
            "label": "Theorie",
            "description": "Bereid je in zes weken online en in je eigen tempo voor op je theorie-examen.",
            "features": "Volledige online videocursus\nOefenvragen\nE-book\n20 oefenexamens",
            "order": 13,
        },
    )


class Migration(migrations.Migration):
    dependencies = [("school", "0011_package_prices_and_theory")]
    operations = [migrations.RunPython(add_online_course, migrations.RunPython.noop)]
