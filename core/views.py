from django.shortcuts import render
from .models import Blog

# Create your views here.

def home(request):
    return render(request, "home.html")


def blog_detail(request, slug):
    blog = Blog.objects.get(slug=slug)
    return render(request, "blog_detail.html", {"blog": blog})


Blog_Category = [
    ("Machine Learning", "Machine Learning"),
    ("Deep Learning", "Deep Learning"),
    ("Generative AI", "Generative AI"),
    ("FastAPI", "FastAPI"),
    ("Database", "Database"),
    ("Preprocessing", "Preprocessing"),
    ("Others", "Others")
]

from django.core.paginator import Paginator

def blog(request):
    selected_category = request.GET.get("category")

    if selected_category:
        blogs = Blog.objects.filter(category=selected_category).order_by("-created_at")
    else:
        blogs = Blog.objects.all().order_by("-created_at")

    # ⭐ PAGINATION (6 blogs per page)
    paginator = Paginator(blogs, 6)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    all_titles = list(Blog.objects.values_list("title", flat=True))

    context = {
        "blogs": page_obj,   # IMPORTANT
        "categories": Blog_Category,
        "active_category": selected_category,
        "all_titles": all_titles,
    }

    return render(request, "blog.html", context)



def project(request):
    return render(request, "project.html")


def contact(request):
    return render(request, "contact.html")


def KaranAdmin(request):
    blogs = Blog.objects.all().order_by("-created_at")
    return render(request, "KaranAdmin.html", {"blogs": blogs})
