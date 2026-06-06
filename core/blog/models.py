from django.db import models
from django.contrib.auth.models import User

class Author(models.Model):
	user = models.OneToOneField(User, on_delete=models.CASCADE)
	bio = models.TextField()

	def __str__(self):
		return f'{self.user}'


class Tag(models.Model):
	name = models.CharField(max_length=50)

	def __str__(self):
		return f'{self.name}'


# post.tags # Обновление Django.tags -> Все теги поста
# tag.posts # python.posts -> Все посты с тегом python
class Post(models.Model):
	title = models.CharField(max_length=200)
	content = models.TextField()
	created_at = models.DateTimeField(auto_now_add=True)
	tags = models.ManyToManyField(Tag, related_name='posts')
	author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='posts')

	def __str__(self):
		return f'{self.title}'


# post.id -> 4
# ...
# comments = Comment.object.get(post_id=post.id).all()
# post.comments.all()

class Comment(models.Model):
	post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
	text = models.TextField()
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return f'{self.text}'





