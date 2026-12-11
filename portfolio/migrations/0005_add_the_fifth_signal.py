from django.db import migrations


def add_the_fifth_signal(apps, schema_editor):
    project = apps.get_model("portfolio", "Project")
    assets = "starter/the-fifth-signal"
    project.objects.using(schema_editor.connection.alias).get_or_create(
        slug="the-fifth-signal",
        defaults={
            "title": "The Fifth Signal",
            "category": "media",
            "summary": (
                "An AI-assisted sci-fi horror film concept about four college students "
                "and a mysterious fifth consciousness signal."
            ),
            "problem": (
                "The $100 Million Movie Challenge pitch brings the film's story, characters, and visual "
                "direction together in one deck. The story follows four college students who join an "
                "overnight AI experiment in a fictional research facility beneath Waco's ALICO building. "
                "When the system detects five consciousness signals, the students try to escape while "
                "questioning whether one of them has been copied."
            ),
            "tools": "TapNow\nByteDance Seedance 2.0 Mini",
            "features": (
                "Three posters explore the visual direction of the sci-fi horror concept.\n"
                "Character profiles introduce Alex, Ryan, Maya, and Ethan.\n"
                "The pitch deck describes the setting, intended audience, and story premise.\n"
                "A generated video excerpt shows Shot 6 featuring Ryan."
            ),
            "contribution": (
                "Team Four developed the film pitch, including the premise, posters, and character "
                "profiles. The Ryan shot was produced using TapNow and ByteDance Seedance 2.0 Mini."
            ),
            "challenge": (
                "The pitch needs to show why the fifth signal matters while keeping the identity of "
                "the possible copy unresolved. The posters establish the visual tone, and the "
                "character profiles give the audience reasons to question each student."
            ),
            "lessons": (
                "A clear premise, cast, and visual style give the poster designs and generated "
                "shots a common reference."
            ),
            "screenshot": f"{assets}/poster.png",
            "screenshot_alt": (
                "The Fifth Signal movie poster showing four students outside the ALICO building at night"
            ),
            "project_pdf": f"{assets}/100-million-movie-challenge.pdf",
            "video_clip": f"{assets}/ryan-shot-6.mp4",
            "video_caption": "Ryan the Fighter, Shot 6",
            "display_order": 16,
            "is_published": True,
        },
    )


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0004_project_media_fields")]

    operations = [migrations.RunPython(add_the_fifth_signal, migrations.RunPython.noop)]
