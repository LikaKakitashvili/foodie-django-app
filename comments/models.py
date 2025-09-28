from django.db import models
from django.contrib.auth.models import User

from recipes.models import Recipe

# Create your models here.
class Comment(models.Model):
    user=models.ForeignKey(User, on_delete=models.CASCADE, null=True,related_name="comments" )
    recipe=models.ForeignKey(Recipe, on_delete=models.CASCADE, related_name="comments")
    text=models.TextField(blank=True, null=True)
    date_added=models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f" comment by {self.user.username}"

    