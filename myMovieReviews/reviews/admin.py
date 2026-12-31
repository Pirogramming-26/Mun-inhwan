from django.contrib import admin
from .models import Director, MovieReview


@admin.register(Director)
class DirectorAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')


@admin.register(MovieReview)
class MovieReviewAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'release_year',
        'director',
        'genre',
        'rating',
        'running_time',
    )

    list_filter = ('genre', 'director', 'release_year')
    search_fields = ('title', 'director__name', 'actors')