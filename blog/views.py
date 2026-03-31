# blog/views.py
from django.shortcuts import render, redirect, get_object_or_404
from .models import Post
from .forms import PostModelForm

# 블로그 홈(글 목록)
def home(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'blog/blog-home.html', {'posts': posts})

# 블로그 상세 페이지
def blog_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'blog/post.html', {'post': post})  

# 글 작성 뷰
def create(request):
    if request.method == 'POST':
        form = PostModelForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('blog:home')
    else:
        form = PostModelForm()
    return render(request, 'blog/form_create.html', {'form': form})

#게시글 목록 조회
def post_list(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, "blog/blog-post.html", {"posts": posts})

#게시글 상세페이지 조회
def post_detail(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    return render(request, "post_detail.html", {"post":post})

#게시글 수정
def post_update(request, pk):
    post = get_object_or_404(Post, pk=pk)

    if request.method == 'POST':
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