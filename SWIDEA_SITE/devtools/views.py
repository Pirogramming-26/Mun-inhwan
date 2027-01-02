from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import DevTool
from .forms import DevToolForm


def devtool_list(request):
    devtools = DevTool.objects.all()
    return render(request, 'devtools/devtool_list.html', {
        'devtools': devtools
    })


def devtool_detail(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)
    return render(request, 'devtools/devtool_detail.html', {
        'devtool': devtool
    })



@login_required
def devtool_create(request):
    if request.method == 'POST':
        form = DevToolForm(request.POST)

        if form.is_valid():
            devtool = form.save()
            return redirect('devtool_detail', pk=devtool.pk)
    else:
        form = DevToolForm()

    return render(request, 'devtools/devtool_form.html', {
        'form': form,
        'title': '개발 도구 등록'
    })



@login_required
def devtool_update(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)

    if request.method == 'POST':
        form = DevToolForm(request.POST, instance=devtool)

        if form.is_valid():
            form.save()
            return redirect('devtool_detail', pk=pk)
    else:
        form = DevToolForm(instance=devtool)

    return render(request, 'devtools/devtool_form.html', {
        'form': form,
        'title': '개발 도구 수정'
    })


@login_required
def devtool_delete(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)

    if request.method == 'POST':
        devtool.delete()
        return redirect('devtool_list')

    return render(request, 'devtools/devtool_confirm_delete.html', {
        'devtool': devtool
    })