from django.contrib import admin

from .models import PortfolioProfile, Project

admin.site.site_header = "AI Portfolio administration"
admin.site.site_title = "AI Portfolio admin"


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "is_published", "display_order")
    list_filter = ("is_published", "category")
    search_fields = ("title", "summary", "tools")
    prepopulated_fields = {"slug": ("title",)}
    fieldsets = (
        (None, {"fields": ("title", "slug", "category", "summary")}),
        (
            "Project details",
            {"fields": ("problem", "tools", "features", "contribution", "challenge", "lessons")},
        ),
        (
            "Visuals and links",
            {
                "fields": (
                    "screenshot", "screenshot_caption", "screenshot_alt", "workflow",
                    "video_clip", "video_caption", "video_poster", "project_pdf",
                    "source_url", "demo_url",
                )
            },
        ),
        ("Visibility", {"fields": ("is_published", "display_order")}),
    )


@admin.register(PortfolioProfile)
class PortfolioProfileAdmin(admin.ModelAdmin):
    fields = ("display_name", "bio", "email", "phone", "github_url", "linkedin_url", "resume")

    def has_add_permission(self, request):
        return super().has_add_permission(request) and not PortfolioProfile.objects.exists()
