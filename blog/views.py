from django.http import HttpResponse, HttpResponseNotFound, HttpResponseBadRequest
from django.shortcuts import render, redirect, get_object_or_404
# from . import data
from django.urls import reverse
from django.contrib import messages
from django.core.paginator import Paginator

from .models import Post, Category
from .forms import PostForm, CategoryForm


from django.db.models import Q

def post_list(request):
    q = (request.GET.get('q') or "").strip()
    cat = (request.GET.get('cat') or "").strip()
    qs = Post.objects.select_related('category').all()

    if q:
        qs = qs.filter(Q(title__icontains=q) | Q(content__icontains=q))

    if cat:

        if cat.isdigit():
            qs = qs.filter(category_id=int(cat))
        else:
            qs = qs.filter(category__title__icontains=cat)

    paginator = Paginator(qs, 5)
    page_number = request.GET.get('page') or 1
    page_obj = paginator.get_page(page_number)

    categories = Category.objects.all()

    return render(request, 'blog/post_list.html', {
        'page_obj': page_obj,
        'posts': page_obj.object_list,
        'q': q,
        'cat': cat,
        'categories': categories,
    })

def post_search(request):
    return post_list(request)

def post_create(request):
    if request.method == "GET":
        form = PostForm()
        return render(request, 'blog/post_form.html', {'form': form, "mode": "create"})
    form = PostForm(request.POST)
    if form.is_valid():
        post = form.save()
        messages.success(request, "Post created successfully")
        return redirect(post)
    messages.error(request, "There were errors in Form")
    return render(request, 'blog/post_form.html', {'form': form, "mode": "create"})

def post_detail_by_pk(request, pk:int):
    post=get_object_or_404(Post,pk=pk)
    return render(request, 'blog/post_detail.html', {'post':post})

def post_detail_by_slug(request, slug:str):
    post=get_object_or_404(Post,slug=slug)
    return render(request, 'blog/post_detail.html', {'post':post})

def post_edit(request, pk:int):
    post = get_object_or_404(Post, pk=pk)
    if request.method == "GET":
        form = PostForm(instance=post)
        return render(request, 'blog/post_form.html', {'form': form, "mode": "edit", "post": post})
    form = PostForm(request.POST, instance=post)
    if form.is_valid():
        post = form.save()
        messages.success(request, "Post edited successfully")
        return redirect(post)
    messages.error(request, "There were errors in Form")
    return render(request, 'blog/post_form.html', {'form': form, "mode": "edit", "post": post})


def post_delete(request, pk:int):
    post=get_object_or_404(Post,pk=pk)
    if request.method == "GET":
        return render(request, 'blog/post_confirm_delete.html', {'post':post})
    post.delete()
    messages.success(request, "Post deleted successfully")
    return redirect('blog:post_list')

def category_create(request):
    if request.method == "GET":
        form = CategoryForm()
        return render(request, 'blog/category_form.html', {'form': form})
    form = CategoryForm(request.POST)
    if form.is_valid():
        cat = form.save()
        messages.success(request, f'Category "{cat.title}" created')
        next_url = request.GET.get('next') or 'blog:post_list'
        return redirect(next_url)
    messages.error(request, "There were errors in Category form")
    return render(request, 'blog/category_form.html', {'form': form})