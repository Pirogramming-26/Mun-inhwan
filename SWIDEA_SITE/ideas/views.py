
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.core.paginator import Paginator
from django.db.models import Count
from django.views.decorators.http import require_POST

from .models import Idea, IdeaStar
from .forms import IdeaForm


def idea_list(request):
    ideas = Idea.objects.annotate(
        star_count=Count('stars')
    ).order_by('-created_at')

    sort = request.GET.get('sort', 'latest')

    if sort == 'interest':
        ideas = ideas.order_by('-interest')
    elif sort == 'star':
        ideas = ideas.order_by('-star_count')
    elif sort == 'name':
        ideas = ideas.order_by('title')

    starred_ids = []

    if request.user.is_authenticated:
        starred_ids = list(
            IdeaStar.objects.filter(
                user=request.user
            ).values_list('idea_id', flat=True)
        )

    paginator = Paginator(ideas, 4)
    page_obj = paginator.get_page(request.GET.get('page'))

    return render(request, 'ideas/idea_list.html', {
        'page_obj': page_obj,
        'sort': sort,
        'starred_ids': starred_ids,
    })


def idea_detail(request, pk):
    idea = get_object_or_404(Idea, pk=pk)

    is_starred = False

    if request.user.is_authenticated:
        is_starred = IdeaStar.objects.filter(
            user=request.user,
            idea=idea
        ).exists()

    return render(request, 'ideas/idea_detail.html', {
        'idea': idea,
        'is_starred': is_starred,
    })


@login_required
def idea_create(request):
    if request.method == 'POST':
        form = IdeaForm(request.POST, request.FILES)

        if form.is_valid():
            idea = form.save()
            return redirect('idea_detail', pk=idea.pk)
    else:
        form = IdeaForm()

    return render(request, 'ideas/idea_form.html', {
        'form': form,
        'title': '아이디어 등록',
    })


@login_required
def idea_update(request, pk):
    idea = get_object_or_404(Idea, pk=pk)

    if request.method == 'POST':
        form = IdeaForm(request.POST, request.FILES, instance=idea)

        if form.is_valid():
            form.save()
            return redirect('idea_detail', pk=idea.pk)
    else:
        form = IdeaForm(instance=idea)

    return render(request, 'ideas/idea_form.html', {
        'form': form,
        'title': '아이디어 수정',
    })


@login_required
def idea_delete(request, pk):
    idea = get_object_or_404(Idea, pk=pk)

    if request.method == 'POST':
        idea.delete()
        return redirect('idea_list')

    return render(request, 'ideas/idea_confirm_delete.html', {
        'idea': idea,
    })


@login_required
@require_POST
def idea_star(request, pk):
    idea = get_object_or_404(Idea, pk=pk)

    star = IdeaStar.objects.filter(
        user=request.user,
        idea=idea
    ).first()

    if star:
        star.delete()
        is_starred = False
    else:
        IdeaStar.objects.create(
            user=request.user,
            idea=idea
        )
        is_starred = True

    return JsonResponse({
        'is_starred': is_starred,
        'star_count': idea.stars.count(),
    })


@login_required
@require_POST
def idea_interest(request, pk):
    idea = get_object_or_404(Idea, pk=pk)

    action = request.POST.get('action')

    if action == 'increase':
        idea.interest += 1
    elif action == 'decrease':
        idea.interest = max(0, idea.interest - 1)
    else:
        return JsonResponse({'error': '잘못된 요청입니다.'}, status=400)

    idea.save()

    return JsonResponse({
        'interest': idea.interest,
    })
