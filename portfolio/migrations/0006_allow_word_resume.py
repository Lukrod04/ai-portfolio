import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('portfolio', '0005_add_the_fifth_signal'),
    ]

    operations = [
        migrations.AlterField(
            model_name='portfolioprofile',
            name='resume',
            field=models.FileField(blank=True, help_text='Upload a PDF or Word document.', upload_to='resume/', validators=[django.core.validators.FileExtensionValidator(['pdf', 'docx'])], verbose_name='Résumé'),
        ),
    ]
