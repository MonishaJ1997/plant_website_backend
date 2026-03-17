from django.urls import path
from .views import HomePageView
from .views import PlantList, CategoryList,PlantDetailView
from .views import BlogListView, BlogDetailView



urlpatterns = [
    path('homepage/', HomePageView.as_view()),
     path("plants/", PlantList.as_view()),
    path("categories/", CategoryList.as_view()),
    path("plants/<int:pk>/", PlantDetailView.as_view()),
    path('blogs/', BlogListView.as_view()),
    path('blogs/<int:pk>/', BlogDetailView.as_view()),
]


