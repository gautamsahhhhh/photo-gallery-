from django.urls import path
from . import views

urlpatterns = [
    path('', views.root_redirect_view, name='root'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('upload/', views.upload_photo_view, name='upload_photo'),
    path('my-photos/', views.my_photos_view, name='my_photos'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile_view, name='profile'),
    path('debug-auth/', views.debug_auth_view, name='debug_auth'),
    path('test-register/', views.test_register_view, name='test_register'),
]
