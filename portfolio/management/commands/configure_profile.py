import base64
import binascii
import json
import os

from django.core.exceptions import ValidationError
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from portfolio.models import PortfolioProfile


class Command(BaseCommand):
    help = "Restore the public profile and résumé from PORTFOLIO_PROFILE_JSON."

    def handle(self, *args, **options):
        config = os.environ.get("PORTFOLIO_PROFILE_JSON")
        if not config:
            return

        try:
            data = json.loads(config)
            if not isinstance(data, dict):
                raise ValueError
            attachment = data.get("resume")
            resume = None
            if attachment:
                resume = ContentFile(
                    base64.b64decode(attachment["base64"], validate=True),
                    name=attachment["name"],
                )
            self.apply_profile(data, resume)
        except (ValueError, TypeError, KeyError, binascii.Error, ValidationError):
            raise CommandError("PORTFOLIO_PROFILE_JSON contains invalid profile data.") from None

        self.stdout.write("Loaded the public portfolio profile.")

    @staticmethod
    def apply_profile(data, resume):
        with transaction.atomic():
            profile = PortfolioProfile.objects.select_for_update().first() or PortfolioProfile()
            for name in ("display_name", "bio", "email", "phone", "github_url", "linkedin_url"):
                if name in data:
                    field = PortfolioProfile._meta.get_field(name)
                    setattr(profile, name, field.clean(data[name], profile))

            if resume is not None:
                field = PortfolioProfile._meta.get_field("resume")
                field.run_validators(resume)
                previous = profile.resume
                same_resume = False
                if previous and previous.storage.exists(previous.name):
                    with previous.open("rb") as attached:
                        same_resume = attached.read() == resume.file.getvalue()
                if not same_resume:
                    profile.resume.save(resume.name, resume, save=False)

            profile.save()
