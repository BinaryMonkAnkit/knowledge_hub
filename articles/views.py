# articles/views.py

from django.http import JsonResponse
from rest_framework.decorators import api_view
from .models import Article
import json

@api_view(['GET'])
def get_articles(request):
    articles = Article.objects.all()
    articles_list = [{
        'id': str(article.id),  # Convert ObjectId to string
        'title': article.title,
        'content': article.content,
        'tags': article.tags
    } for article in articles]
    return JsonResponse(articles_list, safe=False)

@api_view(['POST'])
def create_article(request):
    data = json.loads(request.body)
    article = Article(
        title=data['title'],
        content=data['content'],
        tags=data['tags'],
        created_by=data['created_by']  # Adjust according to your user model
    )
    article.save()
    return JsonResponse({"message": "Article created!", "id": str(article.id)}, status=201)

@api_view(['GET'])
def get_article(request, article_id):
    article = Article.objects.get(id=article_id)
    return JsonResponse({
        'title': article.title,
        'content': article.content,
        'tags': article.tags,
        'summary': article.summary
    })

@api_view(['PUT'])
def update_article(request, article_id):
    data = json.loads(request.body)
    article = Article.objects.get(id=article_id)
    article.title = data.get('title', article.title)
    article.content = data.get('content', article.content)
    article.tags = data.get('tags', article.tags)
    article.save()
    return JsonResponse({"message": "Article updated!"})

@api_view(['DELETE'])
def delete_article(request, article_id):
    article = Article.objects.get(id=article_id)
    article.delete()
    return JsonResponse({"message": "Article deleted!"})

@api_view(['POST'])
def summarize_article(request, article_id):
    # Implement your summarization logic here
    article = Article.objects.get(id=article_id)
    summary = summarize_with_llm(article.content)  # Placeholder for LLM integration
    article.summary = summary
    article.save()
    return JsonResponse({'summary': summary})
