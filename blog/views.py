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
    return render(request, 'blog/blog-post.html', {'post': post})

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