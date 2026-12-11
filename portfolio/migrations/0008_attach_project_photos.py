from django.db import migrations


PHOTOS = {
    "baylor-information-chatbot": (
        "Baylor Information Chatbot in Chatbase",
        "Baylor chatbot welcome screen with a field for asking questions",
    ),
    "courtline": (
        "Riverside Fall League dashboard",
        "Courtline's league dashboard showing the Riverside demo league and its schedule and roster details",
    ),
    "game-rating-predictor": (
        "Game Rating Predictor test results",
        "Confusion matrix and 85 percent accuracy on the 500-game test set",
    ),
    "handyman-service-workflow": (
        "Handyman Service Workflow in n8n",
        "The n8n canvas showing the handyman intake, pricing, scheduling, and messaging steps",
    ),
    "langchain-job-search-agent": (
        "n8n design reference for the LangChain agent",
        "The reference n8n canvas with a chat agent, Adzuna search, structured output, and Google Sheets",
    ),
}


def attach_project_photos(apps, schema_editor):
    project = apps.get_model("portfolio", "Project")
    projects = project.objects.using(schema_editor.connection.alias)
    for slug, (caption, alt) in PHOTOS.items():
        projects.filter(slug=slug).update(
            screenshot=f"starter/project-photos/{slug}.png",
            screenshot_caption=caption,
            screenshot_alt=alt,
        )

    projects.filter(slug="the-fifth-signal").update(
        screenshot_caption="The Fifth Signal movie poster",
        video_poster="starter/the-fifth-signal/trailer-still.png",
    )


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0007_project_photo_fields")]

    operations = [migrations.RunPython(attach_project_photos, migrations.RunPython.noop)]
