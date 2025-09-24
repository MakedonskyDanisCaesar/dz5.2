from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=255)
    birth_year = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.name} ({self.birth_year})"

class Book(models.Model):
    title = models.CharField(max_length=255)
    publish_year = models.PositiveIntegerField()
    author = models.ForeignKey(Author, related_name='books', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.title} — {self.author.name}"
