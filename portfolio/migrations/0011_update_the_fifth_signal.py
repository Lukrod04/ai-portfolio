from django.db import migrations


def update_the_fifth_signal(apps, schema_editor):
    project = apps.get_model("portfolio", "Project")
    project.objects.using(schema_editor.connection.alias).filter(slug="the-fifth-signal").update(
        summary=(
            "Created for the Google AI Studio Media Project, this sci-fi horror concept follows "
            "four college students who detect a mysterious fifth consciousness signal."
        ),
        contribution=(
            "I helped put the videos together and worked on the AI prompts.\n\n"
            "Team Four developed the film pitch, including the premise, posters, and character "
            "profiles. The Ryan shot was produced using TapNow and ByteDance Seedance 2.0 Mini."
        ),
    )


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0010_profile_phone")]

    operations = [migrations.RunPython(update_the_fifth_signal, migrations.RunPython.noop)]
