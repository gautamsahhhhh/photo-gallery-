from django.urls import path
from . import views

urlpatterns = [
    path('', views.root_redirect_view, name='root'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('upload/', views.upload_photo_view, name='upload_photo'),
    path('my-photos/', views.my_photos_view, name='my_photos'),
    path('edit-photo/<int:photo_id>/', views.edit_photo_view, name='edit_photo'),
    path('delete-photo/<int:photo_id>/', views.delete_photo_view, name='delete_photo'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile_view, name='profile'),
    path('edit-profile/', views.edit_profile_view, name='edit_profile'),
    path('edit-credentials/', views.edit_credentials_view, name='edit_credentials'),
    path('debug-auth/', views.debug_auth_view, name='debug_auth'),
    path('test-register/', views.test_register_view, name='test_register'),
]
