from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    display_name = models.CharField(
        max_length=100
    )

    avatar = models.ImageField(
        upload_to='avatars/',
        default='default.jpg'
    )

    bio = models.TextField(
        blank=True
    )

    is_private = models.BooleanField(
        default=False
    )

    followers = models.ManyToManyField(
        User,
        related_name='following',
        blank=True
    )

    def followers_count(self):
        return self.followers.count()

    def following_count(self):
        return Profile.objects.filter(
            followers=self.user
        ).count()

    def __str__(self):
        return self.display_name


from django.contrib.auth.models import User

class Post(models.Model):

    POST_TYPES = (
        ('image', 'Image'),
        ('video', 'Video'),
        ('audio', 'Audio'),
        ('text', 'Text'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    title = models.CharField(max_length=200)

    caption = models.TextField(blank=True)

    tags = models.CharField(
        max_length=300,
        blank=True,
        help_text="#cat #music #meow"
    )

    image = models.ImageField(
        upload_to='posts/images/',
        blank=True,
        null=True
    )

    video = models.FileField(
        upload_to='posts/videos/',
        blank=True,
        null=True
    )

    audio = models.FileField(
        upload_to='posts/audios/',
        blank=True,
        null=True
    )

    album_cover = models.ImageField(
        upload_to='posts/covers/',
        blank=True,
        null=True
    )

    post_type = models.CharField(
        max_length=10,
        choices=POST_TYPES,
        default='text'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    likes = models.ManyToManyField(
        User,
        related_name='liked_posts',
        blank=True
    )

    def total_likes(self):
        return self.likes.count()

    def total_comments(self):
        return self.comments.count()

    def __str__(self):
        return self.caption


class Comment(models.Model):

    post = models.ForeignKey(
        Post,
        related_name='comments',
        on_delete=models.CASCADE
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    text = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.text


class Notification(models.Model):

    sender = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='sent_notifications'
    )

    receiver = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='received_notifications'
    )

    message = models.CharField(
        max_length=255
    )

    is_read = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )


class FollowRequest(models.Model):

    sender = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='sent_requests'
    )

    receiver = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='received_requests'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

