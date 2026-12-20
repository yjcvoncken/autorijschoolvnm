from django.db import migrations


def update_packages(apps, schema_editor):
    packages = apps.get_model("school", "Package").objects.using(schema_editor.connection.alias)
    for name, price in {'Pakket A': '€ 1.075', 'Pakket B': '€ 1.775', 'Pakket C': '€ 2.475'}.items():
        packages.filter(name=name).update(price=price)

    for package in [
        {"name": "Proefles", "price": "€ 75", "label": "Kennismaking", "description": "Maak kennis met de instructeur en krijg advies over je lespakket.", "features": "Proefles\nPersoonlijk advies", "order": 9},
        {"name": "Compleet Max", "price": "€ 129,95", "label": "Theorie", "description": "Bereid je voor op je theorie-examen met een dagcursus en online oefenmateriaal.", "features": "Dagcursus\nVolledige online videocursus\nOefenvragen\nE-book\n40 oefenexamens", "order": 10},
        {"name": "Compleet Plus", "price": "€ 119,95", "label": "Theorie", "description": "Bereid je voor op je theorie-examen met een dagcursus en online oefenmateriaal.", "features": "Dagcursus\nVolledige online videocursus\nOefenvragen\nE-book\n3 oefenexamens", "order": 11},
        {"name": "Compleet", "price": "€ 99,95", "label": "Theorie", "description": "Bereid je voor op je theorie-examen met een dagcursus en online oefenmateriaal.", "features": "Dagcursus\nSamenvattingsvideo’s\nOefenvragen\nE-book\n3 oefenexamens", "order": 12},
    ]:
        packages.update_or_create(name=package.pop("name"), defaults=package)


class Migration(migrations.Migration):
    dependencies = [("school", "0010_pageviewdaily")]
    operations = [migrations.RunPython(update_packages, migrations.RunPython.noop)]
