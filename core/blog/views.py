from django.shortcuts import render
from django.http import HttpResponse

from .models import Post


def home(request):
	return HttpResponse('Главная страница!')


def post_list(request):
	posts = Post.objects.all()
	print(posts)
	return render(request, 'posts.html', context={'posts': posts})


def post_detail(request, pk):
	post = Post.objects.get(pk=pk)
	return render(request, 'post_detail.html', context={'post': post})
