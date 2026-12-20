from django.db import migrations


def update_prices(apps, schema_editor):
    packages = apps.get_model("school", "Package").objects.using(schema_editor.connection.alias)
    packages.filter(name="Losse rijles").update(price="€ 75")
    packages.filter(name__in=["Praktijkexamen", "BNOR-examen", "Faalangstexamen"]).update(price="€ 375")
    packages.filter(name="Tussentijdse toets").update(price="€ 350")


class Migration(migrations.Migration):
    dependencies = [("school", "0012_online_course")]
    operations = [migrations.RunPython(update_prices, migrations.RunPython.noop)]
