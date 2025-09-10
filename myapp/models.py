from django.db import models

class Author(models.Model):
    fullname = models.CharField(max_length=50)
    username = models.CharField(max_length=50)
    bio = models.TextField(blank=True,null=True)
    def __str__(self):
        return self.fullname


class Book(models.Model):
    title = models.CharField(max_length=250)
    author = models.ForeignKey(Author,on_delete=models.CASCADE)
    price = models.IntegerField()
    def __str__(self):
        return self.title
