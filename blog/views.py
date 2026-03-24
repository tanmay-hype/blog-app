from django.shortcuts import render, get_object_or_404
from datetime import datetime

from .models import Post

all_post = [
    
]

def get_date(post):
    return post.get("date")

# Create your views here.
def starting_page(request):
    sorted_posts = sorted(all_post, key=get_date, reverse=True)
    latest_posts = sorted_posts[-3:]
    return render(request , "blog/index.html", {
        "posts": latest_posts
        })

def posts(request):
    all_posts = Post.objects.all()
    return render(request, "blog/all-posts.html", {"posts": all_posts})


def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug)
    return render(request, "blog/post-detail.html", {"post": post})
   