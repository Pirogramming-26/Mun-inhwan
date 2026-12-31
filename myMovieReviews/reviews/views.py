from django.shortcuts import render, get_object_or_404
from .models import Director, MovieReview


def review_list(request):
    reviews = MovieReview.objects.all()

    # 영화 제목 검색
    search = request.GET.get('search', '')
    if search:
        reviews = reviews.filter(title__icontains=search)

    # 장르 필터
    genre = request.GET.get('genre')
    if genre:
        reviews = reviews.filter(genre=genre)

    # 정렬
    sort = request.GET.get('sort', 'title')

    if sort == 'rating':
        reviews = reviews.order_by('-rating')
    elif sort == 'running_time':
        reviews = reviews.order_by('running_time')
    else:
        reviews = reviews.order_by('title')

    context = {
        'reviews': reviews,
        'genre_choices': MovieReview.GENRE_CHOICES,
        'selected_genre': genre,
        'selected_sort': sort,
        'search': search,
    }

    return render(request, 'reviews/review_list.html', context)


def review_detail(request, pk):
    review = get_object_or_404(MovieReview, pk=pk)

    hours = review.running_time // 60
    minutes = review.running_time % 60

    return render(request, 'reviews/review_detail.html', {
        'review': review,
        'hours': hours,
        'minutes': minutes,
    })


def director_detail(request, pk):
    director = get_object_or_404(Director, pk=pk)

    return render(request, 'reviews/director_detail.html', {
        'director': director,
        'movies': director.movies.all(),
    })