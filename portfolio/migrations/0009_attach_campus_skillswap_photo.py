from django.db import migrations


def attach_campus_skillswap_photo(apps, schema_editor):
    project = apps.get_model("portfolio", "Project")
    project.objects.using(schema_editor.connection.alias).filter(slug="campus-skillswap").update(
        screenshot="starter/project-photos/campus-skillswap.png",
        screenshot_caption="Campus SkillSwap homepage",
        screenshot_alt="Campus SkillSwap homepage with a skill search box and category buttons",
    )


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0008_attach_project_photos")]

    operations = [migrations.RunPython(attach_campus_skillswap_photo, migrations.RunPython.noop)]
