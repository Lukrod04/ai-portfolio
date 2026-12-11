from django.db import migrations


def add_handyman_service_workflow(apps, schema_editor):
    project = apps.get_model("portfolio", "Project")
    project.objects.using(schema_editor.connection.alias).get_or_create(
        slug="handyman-service-workflow",
        defaults={
            "title": "Handyman Service Workflow",
            "category": "automation",
            "summary": (
                "An n8n workflow that turns handyman requests into price quotes and proposed appointment times."
            ),
            "problem": (
                "A handyman business has to review each request, check service prices and fees, "
                "suggest a time, and follow up with the customer. This workflow handles those steps "
                "from a spreadsheet intake and alerts the owner when a request needs review."
            ),
            "tools": "n8n\nOpenAI\nGoogle Sheets\nGmail\nJavaScript",
            "features": (
                "Starts when a new customer request is added to Google Sheets.\n"
                "Uses a service catalog to identify the requested work and flag missing details.\n"
                "Looks up the base price, travel fee, and urgency fee, then calculates the total in JavaScript.\n"
                "Proposes appointment times based on the request.\n"
                "Drafts and emails the quote through Gmail. Separate branches notify the owner "
                "when intake or scheduling needs review."
            ),
            "contribution": (
                "Built the n8n workflow and connected the intake, pricing, scheduling, and "
                "communications agents to spreadsheet lookups, structured outputs, and Gmail."
            ),
            "challenge": (
                "Each agent works with a different part of the request. The workflow uses structured "
                "outputs to carry the right fields forward and merges customer details with pricing "
                "before calculating the quote."
            ),
            "lessons": (
                "Structured outputs make agent handoffs easier to check. JavaScript performs the "
                "price calculation in cents, and review branches let the owner handle requests that "
                "need clarification or scheduling input."
            ),
            "workflow": (
                "Read a new request from Google Sheets\n"
                "Identify the service and check request details\n"
                "Look up prices and calculate the quote\n"
                "Propose appointment times\n"
                "Email the quote or route the request to the owner"
            ),
            "display_order": 15,
            "is_published": True,
        },
    )


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0002_starter_content")]

    operations = [migrations.RunPython(add_handyman_service_workflow, migrations.RunPython.noop)]
