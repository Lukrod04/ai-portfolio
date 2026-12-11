from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('portfolio', '0006_allow_word_resume'),
    ]

    operations = [
        migrations.AddField(
            model_name='project',
            name='screenshot_caption',
            field=models.CharField(blank=True, max_length=160),
        ),
        migrations.AddField(
            model_name='project',
            name='video_poster',
            field=models.ImageField(blank=True, upload_to='projects/video-posters/', verbose_name='Video preview image'),
        ),
    ]
