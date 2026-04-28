# blog/views.py
from django.shortcuts import render, redirect, get_object_or_404
from .models import Post, Comment
from .forms import PostModelForm, CommentForm
from django.core.paginator import Paginator


# 블로그 홈(글 목록)
def home(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'blog/blog-home.html', {'posts': posts})

# 블로그 상세 페이지
def blog_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    comment_form = CommentForm()
    context = {
        'post': post,
        'comment_form': comment_form
    }
    return render(request, 'blog/post.html', context)

# 글 작성 뷰
def create(request):
    if request.method == 'POST' or request.method == 'FILES':
        form = PostModelForm(request.POST, request.FILES)
        if form.is_valid():
            # form.save()
            unfinished_form = form.save(commit=False)
            unfinished_form.author = request.user
            unfinished_form.save()
            return redirect('blog:home')
    else:
        form = PostModelForm()
    return render(request, 'blog/form_create.html', {'form': form})

#게시글 목록 조회
def post_list(request):
    posts = Post.objects.all().order_by('-created_at')
    my_paginator = Paginator(posts, 3)
    page_num = request.GET.get('page')
    posts = my_paginator.get_page(page_num)
    return render(request, "blog/blog-post.html", {"posts": posts})

#게시글 수정
def post_update(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if request.method == 'POST' or request.method == 'FILES':
        form = PostModelForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect('blog:post', pk=pk)
    else:
        form = PostModelForm(instance=post)
        
    return render(request, 'blog/form_create.html', {'form': form})
    
def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk)
    post.delete()
    return redirect('blog:home')

# 댓글 작성
def create_comment(request, id):
    filled_form = CommentForm(request.POST)
    if filled_form.is_valid():
        finished_form = filled_form.save(commit=False)
        finished_form.article = get_object_or_404(Post, pk=id)
        finished_form.author = request.user
        finished_form.save()
    return redirect('blog:post', pk=id)


# 댓글 수정
def update_comment(request, post_id, com_id):
    comment = Comment.objects.get(id=com_id)
    
    if request.method == "POST":
        updated_form = CommentForm(request.POST, instance=comment)
        if updated_form.is_valid():
            updated_form.save()
            return redirect('blog:post', pk=post_id) 
    else:
        comment_form = CommentForm(instance=comment)

    return render(request, 'blog/comment_update.html', {
        'comment_form': comment_form,
        'post_id': post_id   
    })

# 댓글 삭제
def delete_comment(request, post_id, com_id):
    comment = Comment.objects.get(id=com_id)
    comment.delete()
    return redirect('blog:post', post_id)