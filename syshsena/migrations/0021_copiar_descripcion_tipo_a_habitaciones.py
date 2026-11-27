from django.db import migrations


def copiar_descripciones_tipo(apps, schema_editor):
    Habitacion = apps.get_model("syshsena", "Habitacion")
    alias = schema_editor.connection.alias

    habitaciones = Habitacion.objects.using(alias).select_related("tipo").all()
    for habitacion in habitaciones.iterator():
        if not habitacion.descripcion and habitacion.tipo_id:
            descripcion_tipo = habitacion.tipo.descripcion or ""
            if descripcion_tipo:
                Habitacion.objects.using(alias).filter(pk=habitacion.pk).update(
                    descripcion=descripcion_tipo
                )


class Migration(migrations.Migration):

    dependencies = [
        ("syshsena", "0020_habitacion_descripcion"),
    ]

    operations = [
        migrations.RunPython(copiar_descripciones_tipo, migrations.RunPython.noop),
    ]
