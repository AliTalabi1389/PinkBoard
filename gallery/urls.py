from django.contrib.auth.views import PasswordChangeView
from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [

    path('', views.home, name='home'),

    path('upload/', views.upload_post, name='upload'),

    path('post/<int:id>/', views.post_detail, name='detail'),

    path('like/<int:id>/', views.like_post, name='like'),

    path('register/', views.register, name='register'),

    path('delete-post/<int:id>/', views.delete_post, name='delete_post'),

    path(
        'delete-comment/<int:id>/',
        views.delete_comment,
        name='delete_comment'
    ),

    path(
        'follow/<int:id>/',
        views.follow_user,
        name='follow'
    ),

    path(
        'notifications/',
        views.notifications,
        name='notifications'
    ),

    path(
        'read/<int:id>/',
        views.read_notification,
        name='read_notification'
    ),

    path(
        'search/',
        views.search,
        name='search'
    ),

    path(
        'edit-profile/',
        views.edit_profile,
        name='edit_profile'
    ),

    path(
        'notifications/',
        views.notifications,
        name='notifications'
    ),

    path(
    'password-change/',
        PasswordChangeView.as_view(
         template_name='password_change.html'
    ),
    name='password_change'
    ),

    path('search/', views.search, name='search'),

    path('post/<int:post_id>/', views.post_detail, name='post_detail'),

    path('profile/<str:username>/', views.profile, name='profile'),


]

urlpatterns += static(
    settings.MEDIA_URL,
    document_root=settings.MEDIA_ROOT
)