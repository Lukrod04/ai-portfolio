# AI Portfolio

A Django portfolio with seven project walkthroughs. Each project has its own page with the problem, tools, features, contribution, challenge, lessons, and a visual.

## Open the site

Run these commands in the `ai_portfolio` folder. The setup migrations load LangChain Job Search Agent, Handyman Service Workflow, The Fifth Signal, Campus SkillSwap, Game Rating Predictor, Baylor Information Chatbot, and Courtline.

```powershell
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8010
```

Open [the portfolio](http://127.0.0.1:8010/). Keep the terminal open while using the site.

On a fresh checkout, create the virtual environment and install the dependencies before running the commands above. Use Python 3.12, 3.13, or 3.14.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Add or edit projects

1. Run `.\.venv\Scripts\python.exe manage.py createsuperuser` once to choose your admin login.
2. Open [Django admin](http://127.0.0.1:8010/admin/) and select **Projects**, then **Add project**.
3. Enter the title, summary, business problem, tools, and features. Add a screenshot or enter workflow steps. Use one tool, feature, or workflow step per line.
4. Check **Published** when it is ready to appear on the site. Use **Display order** to choose its position. The first project appears in the home page spotlight.

Use **Visuals and links** to attach a project PDF or video clip. The Skills page updates from the tools on published projects.

## Set up your profile

Open **Portfolio profile** in Django admin to add your name, edit the About page, upload your résumé as a PDF or Word document, and enter the email, phone number, and social links you want to show on Contact.

## Deploy on Render

The `render.yaml` blueprint defines a free Python web service. It collects static files during the build and rebuilds the SQLite database from the project migrations on startup. A free service can take a minute to wake up after being idle. Changes made in the hosted admin last until Render resets its filesystem.

Set `PORTFOLIO_PROFILE_JSON` in the service's environment to restore the public profile on every startup. It accepts `display_name`, `bio`, `email`, `phone`, `github_url`, `linkedin_url`, and an optional `resume` object with its `name` and `base64` file contents. Render generates the Django secret key. Store your profile configuration in Render's environment settings.

## Find your way around the code

- `config/` contains the Django settings and app entry points.
- `portfolio/models.py` defines the project and profile fields.
- `portfolio/views.py` and `portfolio/urls.py` connect the pages to their data.
- `portfolio/templates/portfolio/` contains the page layouts. The shared stylesheet is `portfolio/static/portfolio/styles.css`.
- `db.sqlite3` holds your local edits. Uploaded screenshots and résumés go in `media/`.
