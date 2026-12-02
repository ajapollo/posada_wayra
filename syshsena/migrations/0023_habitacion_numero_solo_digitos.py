import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("syshsena", "0022_configuracionhotel_banner_video"),
    ]

    operations = [
        migrations.AlterField(
            model_name="habitacion",
            name="numero",
            field=models.CharField(
                max_length=10,
                validators=[
                    django.core.validators.RegexValidator(
                        message="El número de habitación debe contener solo dígitos.",
                        regex="\\A[0-9]{1,10}\\Z",
                    ),
                ],
                verbose_name="Número / Identificador",
            ),
        ),
    ]
