from django.core.files.storage import default_storage
from django.db.models import Q
from django.http import FileResponse, Http404
from django.shortcuts import get_object_or_404, render

from .models import PortfolioProfile, Project


def published_projects():
    return Project.objects.filter(is_published=True)


def home(request):
    projects = list(published_projects()[:4])
    return render(
        request,
        "portfolio/home.html",
        {
            "profile": PortfolioProfile.objects.first(),
            "featured_project": projects[0] if projects else None,
            "more_projects": projects[1:],
        },
    )


def projects(request):
    return render(request, "portfolio/projects.html", {"projects": published_projects()})


def project_detail(request, slug):
    project = get_object_or_404(published_projects(), slug=slug)
    return render(request, "portfolio/project_detail.html", {"project": project})


def about(request):
    return render(request, "portfolio/about.html", {"profile": PortfolioProfile.objects.first()})


def skills(request):
    projects_by_tool = {}
    for project in published_projects():
        for tool in project.tool_list:
            projects_by_tool.setdefault(tool, []).append(project)

    tools = sorted(projects_by_tool.items(), key=lambda item: item[0].casefold())
    return render(request, "portfolio/skills.html", {"tools": tools})


def resume(request):
    return render(request, "portfolio/resume.html", {"profile": PortfolioProfile.objects.first()})


def contact(request):
    return render(request, "portfolio/contact.html", {"profile": PortfolioProfile.objects.first()})


def public_media(request, asset):
    project_asset = published_projects().filter(
        Q(screenshot=asset) | Q(project_pdf=asset) | Q(video_clip=asset) | Q(video_poster=asset)
    ).exists()
    if not project_asset:
        profile = PortfolioProfile.objects.only("resume").first()
        if not profile or profile.resume.name != asset:
            raise Http404

    try:
        file = default_storage.open(asset, "rb")
    except FileNotFoundError as error:
        raise Http404 from error
    return FileResponse(file)
