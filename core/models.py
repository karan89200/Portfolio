from django.db import models
from django.utils.text import slugify

Blog_Category = [
    ("Machine Learning", "Machine Learning"),
    ("Deep Learning", "Deep Learning"),
    ("Generative AI", "Generative AI"),
    ("FastAPI", "FastAPI"),
    ("Database", "Database"),
    ("Preprocessing", "Preprocessing"),
    ("Others", "Others"),
]

class Blog(models.Model):
    title = models.CharField(max_length=200, default="Untitled Blog")
    slug = models.SlugField(unique=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    content = models.TextField()
    category = models.CharField(choices=Blog_Category, default="Machine Learning")

    def save(self, *args, **kwargs):
        if not self.slug:
            slug_base = slugify(self.title)
            if slug_base == "":
                slug_base = "blog"
            # Ensure unique slug
            slug_candidate = slug_base
            counter = 1
            while Blog.objects.filter(slug=slug_candidate).exists():
                slug_candidate = f"{slug_base}-{counter}"
                counter += 1
            self.slug = slug_candidate

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
