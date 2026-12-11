from django.db import migrations


STARTER_PROJECTS = {
    "langchain-job-search-agent": {
        "title": "LangChain Job Search Agent",
        "category": "agent",
        "summary": "A conversational agent that searches for relevant jobs and saves the results in Google Sheets.",
        "problem": (
            "Students can spend hours checking job listings against their location, skills, and "
            "preferences. The agent turns a conversation about those requirements into a job search "
            "and a spreadsheet of results to review."
        ),
        "tools": "LangChain\nLangGraph\nPython\nAdzuna\nGoogle Sheets",
        "features": (
            "Turns a chat into a structured profile and asks the student to confirm it.\n"
            "Searches Adzuna and checks listings against the student's requirements.\n"
            "Reviews qualifications against evidence from each listing.\n"
            "Adds or updates listings in Google Sheets to avoid duplicate rows."
        ),
        "contribution": (
            "Implemented the conversational workflow, job search, matching checks, and spreadsheet export."
        ),
        "challenge": (
            "A job title can look relevant even when the listing requires different experience or "
            "a different location. The workflow combines explicit checks with an AI review grounded "
            "in the listing."
        ),
        "lessons": (
            "A confirmation step lets the student catch mistakes before the search. Rules and "
            "structured model outputs also make matching decisions easier to review."
        ),
        "workflow": "Describe job preferences\nConfirm the search profile\nFind and review listings\nSave results to Google Sheets",
        "display_order": 10,
    },
    "campus-skillswap": {
        "title": "Campus SkillSwap",
        "category": "web-app",
        "summary": "A Django app where students share skills, request sessions, and leave reviews.",
        "problem": (
            "Students who want to learn a skill need a way to find classmates who can help, "
            "request a session, and review their experience afterward."
        ),
        "tools": "Django\nPython\nSQLite",
        "features": (
            "Browse public listings and search by title or category.\n"
            "Create an account and manage personal skill posts.\n"
            "Request sessions and keep track of them in a dashboard.\n"
            "Leave a rating and written review."
        ),
        "contribution": (
            "Built the Django models, views, templates, and account flows for listings, requests, and reviews."
        ),
        "challenge": (
            "Listings are public, while editing and deleting a post are reserved for its owner. "
            "Those permissions have to be enforced in the view as well as reflected in the interface."
        ),
        "lessons": (
            "Model relationships connect people, skills, requests, and reviews. Database constraints "
            "keep rules such as one review per learner per skill consistent."
        ),
        "workflow": "Post a skill\nFind a classmate's listing\nRequest a session\nLeave a review",
        "display_order": 20,
    },
    "game-rating-predictor": {
        "title": "Game Rating Predictor",
        "category": "machine-learning",
        "summary": "A scikit-learn classifier that predicts video game age-rating categories from content descriptors.",
        "problem": (
            "Reviewing content descriptors manually takes time. The model uses previously labeled "
            "examples to estimate an age-rating category for each game in a dataset."
        ),
        "tools": "scikit-learn\npandas\nPython\nopenpyxl",
        "features": (
            "Validates input columns and separates features from the target labels.\n"
            "Trains a Random Forest on the labeled training set.\n"
            "Exports one predicted rating per game to an Excel workbook.\n"
            "The baseline correctly predicted 425 of 500 ratings in the supplied test set."
        ),
        "contribution": (
            "Built the training, evaluation, and workbook export pipeline and compared alternative classifiers."
        ),
        "challenge": (
            "Some training examples have identical features and different ratings. "
            "The available descriptors cannot distinguish those cases."
        ),
        "lessons": (
            "Keeping target labels out of the input features prevents leakage. Training-set "
            "cross-validation supports model comparison, and a separate test set measures performance."
        ),
        "workflow": "Load and validate CSV data\nTrain on labeled examples\nPredict and evaluate ratings\nExport predictions to Excel",
        "display_order": 30,
    },
    "baylor-information-chatbot": {
        "title": "Baylor Information Chatbot",
        "category": "chatbot",
        "summary": "A Chatbase assistant for questions about Baylor University admissions, academics, and campus life.",
        "problem": (
            "Prospective students and families often have questions spread across multiple "
            "university pages. A conversation can help them find relevant information and official resources."
        ),
        "tools": "Chatbase\nPrompt design",
        "features": (
            "Offers starting questions about Baylor's values, majors, and student life.\n"
            "Uses supplied university sources to answer common questions.\n"
            "Supports follow-up questions and directs users to official resources."
        ),
        "contribution": (
            "Defined the assistant's purpose, starting questions, response style, and use of official sources."
        ),
        "challenge": (
            "Broad questions can invite unsupported answers. The assistant's instructions call for "
            "grounded answers and clarification when a question is ambiguous."
        ),
        "lessons": (
            "Specifying the audience, source material, and behavior for follow-up questions makes "
            "the assistant's scope easier to understand and test."
        ),
        "workflow": "Ask a Baylor question\nUse official university information\nAnswer or direct to a resource",
        "demo_url": "https://www.chatbase.co/yvAeKmpNKM7DDMEaM8jdy",
        "display_order": 40,
    },
    "courtline": {
        "title": "Courtline",
        "category": "web-app",
        "summary": "A Django app for scheduling pickleball leagues, recording scores, and seeding playoffs.",
        "problem": (
            "League organizers have to coordinate courts, rosters, match times, and results. "
            "Courtline keeps that information together so organizers and players can follow the season."
        ),
        "tools": "Django\nPython\nJavaScript\nSQLite",
        "features": (
            "Creates schedules for four-week leagues and single-day tournaments.\n"
            "Uses division codes for spectator access and personal codes for players.\n"
            "Tracks scores and standings and creates a single-elimination playoff bracket.\n"
            "Supports co-organizers and lets organizers reuse a roster for a new season."
        ),
        "contribution": (
            "Built the web dashboard and Django flows for league setup, access, scheduling, and scoring."
        ),
        "challenge": (
            "Schedules have to account for different formats, court capacity, and time windows. "
            "The app previews a schedule before the organizer saves it."
        ),
        "lessons": (
            "Giving organizers, players, and spectators distinct access makes the workflow clearer "
            "and keeps score changes tied to the right people."
        ),
        "workflow": "Set up the league and roster\nPreview the match schedule\nRecord scores and standings\nSeed playoff matches",
        "demo_url": "https://courtline-production.up.railway.app/",
        "display_order": 50,
    },
}


def add_starter_content(apps, schema_editor):
    project = apps.get_model("portfolio", "Project")
    profile = apps.get_model("portfolio", "PortfolioProfile")
    database = schema_editor.connection.alias

    for slug, fields in STARTER_PROJECTS.items():
        project.objects.using(database).get_or_create(
            slug=slug, defaults={"is_published": True, **fields}
        )

    profile.objects.using(database).get_or_create(
        pk=1,
        defaults={
            "bio": (
                "My projects explore how AI and software can solve practical problems, from finding "
                "relevant jobs to helping students exchange skills and managing a pickleball league.\n\n"
                "This portfolio brings together work in Python, Django, conversational AI, and "
                "machine learning. Each project page explains what it does and how it was built."
            )
        },
    )


class Migration(migrations.Migration):
    dependencies = [("portfolio", "0001_initial")]

    operations = [migrations.RunPython(add_starter_content, migrations.RunPython.noop)]
