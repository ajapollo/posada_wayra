from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("syshsena", "0021_copiar_descripcion_tipo_a_habitaciones"),
    ]

    operations = [
        migrations.AddField(
            model_name="configuracionhotel",
            name="banner_video",
            field=models.FileField(
                blank=True,
                null=True,
                upload_to="alojamientos/banners/",
                verbose_name="Video del banner",
            ),
        ),
    ]
