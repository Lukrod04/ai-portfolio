import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('portfolio', '0003_handyman_service_workflow'),
    ]

    operations = [
        migrations.AddField(
            model_name='project',
            name='project_pdf',
            field=models.FileField(blank=True, upload_to='projects/documents/', validators=[django.core.validators.FileExtensionValidator(['pdf'])], verbose_name='Project PDF'),
        ),
        migrations.AddField(
            model_name='project',
            name='video_caption',
            field=models.CharField(blank=True, max_length=120),
        ),
        migrations.AddField(
            model_name='project',
            name='video_clip',
            field=models.FileField(blank=True, upload_to='projects/videos/', validators=[django.core.validators.FileExtensionValidator(['mp4', 'webm'])]),
        ),
    ]
