from django.db import models
from django.conf import settings
from devtools.models import DevTool


class Idea(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='ideas/')
    content = models.TextField()
    interest = models.IntegerField(default=0)
    devtool = models.ForeignKey(
        DevTool,
        on_delete=models.CASCADE,
        related_name='ideas'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class IdeaStar(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )
    idea = models.ForeignKey(
        Idea,
        on_delete=models.CASCADE,
        related_name='stars'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'idea'],
                name='unique_user_idea_star'
            )
        ]

    def __str__(self):
        return f'{self.user} - {self.idea}'