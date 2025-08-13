from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseRedirect
from django.contrib import messages
from .models import Album, Photo, Like, Comment
from .forms import PhotoUploadForm, CustomUserCreationForm
from django.db.models import Count
from .models import Category

# Redirect root to login

def root_redirect_view(request):
    return redirect('login')

# User Dashboard Overview
@login_required
def dashboard_view(request):
    user = request.user
    total_albums = Album.objects.filter(created_by=user).count()
    total_photos = Photo.objects.filter(uploaded_by=user).count()
    likes_received = Like.objects.filter(photo__uploaded_by=user).count()
    comments_received = Comment.objects.filter(photo__uploaded_by=user).count()
    most_liked_photo = (
        Photo.objects.filter(uploaded_by=user)
        .annotate(num_likes=Count('likes'))
        .order_by('-num_likes')
        .first()
    )
    context = {
        'total_albums': total_albums,
        'total_photos': total_photos,
        'likes_received': likes_received,
        'comments_received': comments_received,
        'most_liked_photo': most_liked_photo,
    }
    return render(request, 'photo/dashboard.html', context)

# User Registration

def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            try:
                user = form.save()
                # Explicitly log in the user
                login(request, user)
                messages.success(request, f'Welcome {user.username}! You have been successfully registered and logged in.')
                print(f"DEBUG: User {user.username} created and logged in successfully")
                return redirect('dashboard')
            except Exception as e:
                messages.error(request, f'Error during registration: {str(e)}')
                print(f"DEBUG: Error during registration: {str(e)}")
        else:
            # Show form errors
            print(f"DEBUG: Form validation failed: {form.errors}")
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'photo/register.html', {'form': form})

# User Login

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')  # Always go to dashboard
    else:
        form = AuthenticationForm()
    return render(request, 'photo/login.html', {'form': form})

# User Logout

def logout_view(request):
    logout(request)
    return redirect('login')

# User Profile

@login_required
def profile_view(request):
    return render(request, 'photo/profile.html')

@login_required
def upload_photo_view(request):
    if request.method == 'POST':
        form = PhotoUploadForm(request.POST, request.FILES)
        if form.is_valid():
            photo = form.save(commit=False)
            photo.uploaded_by = request.user
            photo.save()
            form.save_m2m()  # Save many-to-many relationships
            messages.success(request, f'Photo "{photo.title}" uploaded successfully!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = PhotoUploadForm()
    
    # Get categories for the form
    categories = Category.objects.all()
    context = {
        'form': form,
        'categories': categories,
    }
    return render(request, 'photo/upload_photo.html', context)

@login_required
def my_photos_view(request):
    user = request.user
    photos = Photo.objects.filter(uploaded_by=user).order_by('-uploaded_at')
    
    context = {
        'photos': photos,
        'total_photos': photos.count(),
    }
    return render(request, 'photo/my_photos.html', context)

# Debug view to check authentication
def debug_auth_view(request):
    context = {
        'user': request.user,
        'is_authenticated': request.user.is_authenticated,
        'session_data': dict(request.session.items()) if hasattr(request, 'session') else {},
    }
    return render(request, 'photo/debug_auth.html', context)

# Test registration view
def test_register_view(request):
    if request.method == 'POST':
        try:
            from django.contrib.auth.models import User
            from django.contrib.auth import login
            
            # Create a test user
            username = f"testuser_{User.objects.count() + 1}"
            user = User.objects.create_user(
                username=username,
                email=f"{username}@test.com",
                password="testpass123"
            )
            
            # Log in the user
            login(request, user)
            
            messages.success(request, f'Test user {username} created and logged in successfully!')
            return redirect('dashboard')
            
        except Exception as e:
            messages.error(request, f'Error creating test user: {str(e)}')
    
    return render(request, 'photo/test_register.html', {})
