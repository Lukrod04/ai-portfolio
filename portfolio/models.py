from django.core.validators import FileExtensionValidator, RegexValidator
from django.db import models
from django.urls import reverse


def nonempty_lines(text):
    return [line.strip() for line in text.splitlines() if line.strip()]


class Project(models.Model):
    class Category(models.TextChoices):
        AGENT = "agent", "AI agent"
        CHATBOT = "chatbot", "Chatbot"
        ML = "machine-learning", "Machine learning"
        WEB_APP = "web-app", "Web application"
        AUTOMATION = "automation", "Workflow automation"
        MEDIA = "media", "AI media"

    title = models.CharField(max_length=120)
    slug = models.SlugField(max_length=120, unique=True)
    category = models.CharField(max_length=24, choices=Category.choices)
    summary = models.CharField(max_length=240, help_text="A one-sentence overview.")
    problem = models.TextField("Business problem")
    tools = models.TextField(help_text="Enter one tool per line.")
    features = models.TextField(help_text="Enter one key feature per line.")
    contribution = models.TextField("Your contribution", blank=True)
    challenge = models.TextField("Biggest challenge", blank=True)
    lessons = models.TextField("What you learned", blank=True)
    workflow = models.TextField(
        blank=True,
        help_text="Enter one short step per line to show a diagram when there is no screenshot.",
    )
    screenshot = models.ImageField(upload_to="projects/", blank=True)
    screenshot_caption = models.CharField(max_length=160, blank=True)
    screenshot_alt = models.CharField(
        "Screenshot description",
        max_length=180,
        blank=True,
        help_text="Describe what the screenshot shows for visitors who use screen readers.",
    )
    project_pdf = models.FileField(
        "Project PDF",
        upload_to="projects/documents/",
        validators=[FileExtensionValidator(["pdf"])],
        blank=True,
    )
    video_clip = models.FileField(
        upload_to="projects/videos/",
        validators=[FileExtensionValidator(["mp4", "webm"])],
        blank=True,
    )
    video_caption = models.CharField(max_length=120, blank=True)
    video_poster = models.ImageField(
        "Video preview image",
        upload_to="projects/video-posters/",
        blank=True,
    )
    source_url = models.URLField("Source code URL", max_length=500, blank=True)
    demo_url = models.URLField("Demo URL", max_length=500, blank=True)
    display_order = models.PositiveSmallIntegerField(
        default=100, help_text="Lower numbers appear first."
    )
    is_published = models.BooleanField(
        "Published", default=False, help_text="Show this project to site visitors."
    )

    class Meta:
        ordering = ("display_order", "title")

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("portfolio:project_detail", kwargs={"slug": self.slug})

    @property
    def tool_list(self):
        return list(dict.fromkeys(nonempty_lines(self.tools)))

    @property
    def feature_list(self):
        return nonempty_lines(self.features)

    @property
    def workflow_steps(self):
        return nonempty_lines(self.workflow)


class PortfolioProfile(models.Model):
    display_name = models.CharField(max_length=100, blank=True)
    bio = models.TextField("About text", blank=True)
    email = models.EmailField("Public email", blank=True)
    phone = models.CharField(
        "Public phone",
        max_length=32,
        validators=[
            RegexValidator(
                r"\A\+?[0-9(). -]*[0-9][0-9(). -]*\Z",
                "Enter a phone number using digits and standard phone punctuation.",
            )
        ],
        blank=True,
    )
    github_url = models.URLField("GitHub profile URL", blank=True)
    linkedin_url = models.URLField("LinkedIn profile URL", blank=True)
    resume = models.FileField(
        "Résumé",
        upload_to="resume/",
        validators=[FileExtensionValidator(["pdf", "docx"])],
        help_text="Upload a PDF or Word document.",
        blank=True,
    )

    class Meta:
        verbose_name_plural = "Portfolio profile"

    def __str__(self):
        return self.display_name or "Portfolio profile"

    @property
    def dialing_number(self):
        number = self.phone.translate(str.maketrans("", "", " ().-"))
        if len(number) == 10 and number.isdigit():
            return f"+1{number}"
        return number
