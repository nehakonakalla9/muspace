from django.db import models

# Create your models here.
class Profile(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField(blank=True)
    following = models.ManyToManyField(
        "self", symmetrical=False, related_name="followers", blank=True
    )


    def __str__(self):
        return self.name


class Post(models.Model):
    person = models.ForeignKey(Profile, on_delete=models.CASCADE)
    caption = models.TextField(blank=True)
    pub_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.caption


