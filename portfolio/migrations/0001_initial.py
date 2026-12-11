import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='PortfolioProfile',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('display_name', models.CharField(blank=True, max_length=100)),
                ('bio', models.TextField(blank=True, verbose_name='About text')),
                ('email', models.EmailField(blank=True, max_length=254, verbose_name='Public email')),
                ('github_url', models.URLField(blank=True, verbose_name='GitHub profile URL')),
                ('linkedin_url', models.URLField(blank=True, verbose_name='LinkedIn profile URL')),
                ('resume', models.FileField(blank=True, upload_to='resume/', validators=[django.core.validators.FileExtensionValidator(['pdf'])], verbose_name='Résumé PDF')),
            ],
            options={
                'verbose_name_plural': 'Portfolio profile',
            },
        ),
        migrations.CreateModel(
            name='Project',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=120)),
                ('slug', models.SlugField(max_length=120, unique=True)),
                ('category', models.CharField(choices=[('agent', 'AI agent'), ('chatbot', 'Chatbot'), ('machine-learning', 'Machine learning'), ('web-app', 'Web application'), ('automation', 'Workflow automation'), ('media', 'AI media')], max_length=24)),
                ('summary', models.CharField(help_text='A one-sentence overview.', max_length=240)),
                ('problem', models.TextField(verbose_name='Business problem')),
                ('tools', models.TextField(help_text='Enter one tool per line.')),
                ('features', models.TextField(help_text='Enter one key feature per line.')),
                ('contribution', models.TextField(blank=True, verbose_name='Your contribution')),
                ('challenge', models.TextField(blank=True, verbose_name='Biggest challenge')),
                ('lessons', models.TextField(blank=True, verbose_name='What you learned')),
                ('workflow', models.TextField(blank=True, help_text='Enter one short step per line to show a diagram when there is no screenshot.')),
                ('screenshot', models.ImageField(blank=True, upload_to='projects/')),
                ('screenshot_alt', models.CharField(blank=True, help_text='Describe what the screenshot shows for visitors who use screen readers.', max_length=180, verbose_name='Screenshot description')),
                ('source_url', models.URLField(blank=True, max_length=500, verbose_name='Source code URL')),
                ('demo_url', models.URLField(blank=True, max_length=500, verbose_name='Demo URL')),
                ('display_order', models.PositiveSmallIntegerField(default=100, help_text='Lower numbers appear first.')),
                ('is_published', models.BooleanField(default=False, help_text='Show this project to site visitors.', verbose_name='Published')),
            ],
            options={
                'ordering': ('display_order', 'title'),
            },
        ),
    ]
