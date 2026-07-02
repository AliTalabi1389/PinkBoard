from django.contrib.auth.models import User
from django.shortcuts import render, redirect, get_object_or_404

from .models import Post, Comment, Notification, FollowRequest

from django.contrib.auth.decorators import login_required

from django.contrib.auth.forms import UserCreationForm

from django.contrib.auth import login

from .models import Profile, Post

from .forms import ProfileForm, UserForm

from django.db.models import Q

from django.contrib.auth.views import PasswordChangeView

from django.contrib.auth.models import User
from .models import Post

from django.contrib.auth.models import User
from django.shortcuts import render, get_object_or_404
from .models import Post

from mutagen.mp3 import MP3
from mutagen.id3 import ID3
from django.core.files.base import ContentFile






def home(request):

    posts = Post.objects.all().order_by('-created_at')

    return render(request, 'home.html', {
        'posts': posts
    })


@login_required
def upload_post(request):

    if request.method == 'POST':

        title = request.POST.get('title')
        caption = request.POST.get('caption')
        tags = request.POST.get('tags')

        media = request.FILES.get('media')

        post = Post.objects.create(
            user=request.user,
            title=title,
            caption=caption,
            tags=tags
        )

        if media:

            content_type = media.content_type

            if content_type.startswith('image'):

                post.image = media
                post.post_type = 'image'

            elif content_type.startswith('video'):

                post.video = media
                post.post_type = 'video'

            elif content_type.startswith('audio'):

                post.post_type = 'audio'

                try:

                    audio_tags = ID3(media)

                    for tag in audio_tags.values():

                        if tag.FrameID == "APIC":

                            post.album_cover.save(
                                f'cover_{media.name}.jpg',
                                ContentFile(tag.data),
                                save=False
                            )

                            break

                except Exception as e:

                    print("No album cover found:", e)

                media.seek(0)

                post.audio = media

        else:

            post.post_type = 'text'

        post.save()

        return redirect('home')

    return render(
        request,
        'upload.html'
    )






def post_detail(request, id):

    post = get_object_or_404(Post, id=id)

    if request.method == 'POST':

        text = request.POST['comment']

        Comment.objects.create(
            post=post,
            user=request.user,
            text=text
        )

    return render(request, 'detail.html', {
        'post': post
    })


@login_required
def like_post(request, id):

    post = Post.objects.get(id=id)

    if request.user in post.likes.all():

        post.likes.remove(request.user)

    else:

        post.likes.add(request.user)

    return redirect('/')


from django.contrib.auth.models import User
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

@login_required
def profile(request, username):

    user_obj = get_object_or_404(
        User,
        username=username
    )

    profile_obj, created = Profile.objects.get_or_create(
        user=user_obj,
        defaults={
            'display_name': user_obj.username
        }
    )

    posts = Post.objects.filter(
        user=user_obj
    ).order_by('-created_at')

    if profile_obj.is_private:

        if request.user not in profile_obj.followers.all():

            if request.user != profile_obj.user:

                return render(
                    request,
                    'private.html',
                    {
                        'profile': profile_obj
                    }
                )

    is_owner = request.user == user_obj

    user_form = UserForm(
        request.POST or None,
        instance=user_obj
    )

    profile_form = ProfileForm(
        request.POST or None,
        request.FILES or None,
        instance=profile_obj
    )

    if request.method == 'POST' and is_owner:

        if user_form.is_valid() and profile_form.is_valid():

            user_form.save()
            profile_form.save()

            return redirect(
                'profile',
                username=user_obj.username
            )

    return render(request, 'profile.html', {

        'profile': profile_obj,

        'posts': posts,

        'posts_count': posts.count(),

        'user_form': user_form,

        'profile_form': profile_form,

        'is_owner': is_owner

    })



def register(request):

    form = UserCreationForm(request.POST or None)

    if form.is_valid():

        user = form.save()

        login(request, user)

        return redirect('/')

    return render(request, 'register.html', {
        'form': form
    })

@login_required
def delete_post(request, id):

    post = get_object_or_404(
        Post,
        id=id,
        user=request.user
    )

    post.delete()

    return redirect('/')

@login_required
def delete_comment(request, id):

    comment = get_object_or_404(Comment, id=id)

    if (
        request.user == comment.user
        or
        request.user == comment.post.user
    ):

        post_id = comment.post.id

        comment.delete()

        return redirect(f'/post/{post_id}/')

    return redirect('/')

from .models import Profile

@login_required
def follow_user(request, user_id):

    target_user = User.objects.get(id=user_id)

    target_profile = target_user.profile

    if target_profile.is_private:

        FollowRequest.objects.create(
            sender=request.user,
            receiver=target_user
        )

        Notification.objects.create(
            sender=request.user,
            receiver=target_user,
            message="sent you a follow request"
        )

    else:

        target_profile.followers.add(request.user)

        Notification.objects.create(
            sender=request.user,
            receiver=target_user,
            message="started following you"
        )

    return redirect('profile', user_id=user_id)


@login_required
def notifications(request):

    notifications = Notification.objects.filter(
        receiver=request.user
    ).order_by('-created_at')

    return render(request, 'notifications.html', {
        'notifications': notifications
    })

@login_required
def read_notification(request, id):

    notification = get_object_or_404(
        Notification,
        id=id,
        receiver=request.user
    )

    notification.is_read = True

    notification.save()

    return redirect('/notifications/')

from django.db.models import Q


@login_required
def edit_profile(request):

    profile = Profile.objects.get(
        user=request.user
    )

    if request.method == 'POST':

        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():

            form.save()

            return redirect(
                'profile',
                username=request.user.username
            )

    else:

        form = ProfileForm(
            instance=profile
        )

    return render(
        request,
        'edit_profile.html',
        {'form': form}
    )


@login_required
def notifications(request):

    notifications = Notification.objects.filter(
        receiver=request.user
    ).order_by('-created_at')

    return render(
        request,
        'notifications.html',
        {'notifications':notifications}
    )


def search(request):

    query = request.GET.get('q')

    users = []
    posts = []

    if query:

        users = User.objects.filter(
            username__icontains=query
        )

        posts = Post.objects.filter(
            Q(caption__icontains=query)
        )

    context = {
        'query': query,
        'users': users,
        'posts': posts,
    }

    return render(
        request,
        'search.html',
        context
    )


