from django.urls import path
from core import views

urlpatterns = [
    path('',views.home,name='home'),
    path('projects/',views.project,name='projects'),
    path('blogs/',views.blog,name='blogs'),
    path('contacts/',views.blog,name='contacts'),
    path("KaranAdmin/",views.KaranAdmin,name='KaranAdmin'),
    path("blogs/<slug:slug>/", views.blog_detail, name="blog_detail"),
]
