from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("syshsena", "0019_capacidad_total_y_politica_ninos"),
    ]

    operations = [
        migrations.AddField(
            model_name="habitacion",
            name="descripcion",
            field=models.TextField(blank=True, default="", verbose_name="Descripción de la habitación"),
        ),
    ]
