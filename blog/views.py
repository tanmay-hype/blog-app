from django.shortcuts import render
from datetime import datetime

all_post = [
    {
        "slug": "hike-in-the-mountains",
        "title": "Mountain Hiking",
        "image": "mountains.jpg",
        "author": "Tanmay",
        "date": datetime(2026, 3, 16),
        "excerpt": "there's nothing like the views you get when hiking in the mountains ! and i wasn't even prepared for what happened whilst i was enjoying the view!",
        "content": "The full content of the post goes here."
    },

    {
        "slug": "programming-is-fun",
        "title": "Programming",
        "image": "coding.jpg",
        "author": "Tanmay",
        "date": datetime(2026, 3, 17),
        "excerpt": "A brief description of the post.",
        "content": "The full content of the post goes here."
    },

    {
        "slug": "traveling-the-world",
        "title": "Traveling",
        "image": "woods.jpg",
        "author": "Tanmay",
        "date": datetime(2026, 3, 18),
        "excerpt": "A brief description of the post.",
        "content": "The full content of the post goes here."
    }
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
    return render(request , "blog/all-posts.html" , {
        "all_posts": all_post
    }) 

def post_detail(request , slug):
   identified_post = next(post for post in all_post if post["slug"] == slug )
   return render(request , "blog/post-detail.html", {
       "post": identified_post
   })