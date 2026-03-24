from django.db import models
from django.core.validators import MinLengthValidator

# Create your models here.
class Tag(models.Model):
    caption = models.CharField(max_length=20)

    def __str__(self):
        return self.caption
    

class Author(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email_address = models.EmailField()

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Post(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(Author, on_delete=models.SET_NULL, null=True, related_name="posts" )
    date = models.DateField(auto_now = True)
    excerpt = models.CharField(max_length=200)
    content = models.TextField( validators=[MinLengthValidator(10)])
    image = models.ImageField(upload_to="posts", blank=True, null=True)
    slug = models.SlugField(unique=True , db_index=True)
    tags = models.ManyToManyField(Tag, blank=True)

    def __str__(self):
        return self.title