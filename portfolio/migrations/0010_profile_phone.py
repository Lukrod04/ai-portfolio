import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('portfolio', '0009_attach_campus_skillswap_photo'),
    ]

    operations = [
        migrations.AddField(
            model_name='portfolioprofile',
            name='phone',
            field=models.CharField(blank=True, max_length=32, validators=[django.core.validators.RegexValidator('\\A\\+?[0-9(). -]*[0-9][0-9(). -]*\\Z', 'Enter a phone number using digits and standard phone punctuation.')], verbose_name='Public phone'),
        ),
    ]
