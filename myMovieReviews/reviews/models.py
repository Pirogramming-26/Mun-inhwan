from django.db import models


class Director(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class MovieReview(models.Model):

    GENRE_CHOICES = [
        ('ACTION', 'Action'),
        ('COMEDY', 'Comedy'),
        ('DRAMA', 'Drama'),
        ('ROMANCE', 'Romance'),
        ('THRILLER', 'Thriller'),
        ('SF', 'SF'),
        ('FANTASY', 'Fantasy'),
        ('ANIMATION', 'Animation'),
        ('HORROR', 'Horror'),
        ('OTHER', 'Other'),
        ('ADVENTURE', 'Adventure'),
    ]

    title = models.CharField(max_length=200)
    release_year = models.PositiveIntegerField()
    director = models.ForeignKey(
        Director,
        on_delete=models.CASCADE,
        related_name='movies'
    )
    actors = models.CharField(max_length=300)
    genre = models.CharField(max_length=20, choices=GENRE_CHOICES)
    rating = models.PositiveSmallIntegerField()
    running_time = models.PositiveIntegerField()
    review = models.TextField()

    def __str__(self):
        return self.title