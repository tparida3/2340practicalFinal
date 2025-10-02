from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Petition(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    voters = models.ManyToManyField(User, related_name = "voted_petitions", blank=True)

    def __str__(self):
        return str(self.title)

    def vote_count(self):
        return self.voters.count()