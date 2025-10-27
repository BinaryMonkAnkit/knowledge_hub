from django.urls import path
from .views import (
    get_articles,
    create_article,
    update_article,
    delete_article,
    get_article,
    summarize_article
)

urlpatterns = [
    path('', get_articles, name='get_articles'),  # Get all articles
    path('create/', create_article, name='create_article'),  # Create an article
    path('<str:article_id>/', get_article, name='get_article'),  # Get single article by ID
    path('<str:article_id>/update/', update_article, name='update_article'),  # Update an article by ID
    path('<str:article_id>/delete/', delete_article, name='delete_article'),  # Delete an article by ID
    path('<str:article_id>/summarize/', summarize_article, name='summarize_article'),  # Summarize article
]
