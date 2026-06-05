from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.shortcuts import redirect, render
from django.urls import reverse_lazy

from .forms import SignUpForm, UserUpdateForm
from .models import User


def home(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'accounts/home.html')


class RoleLoginView(LoginView):
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy('dashboard')


def signup(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = SignUpForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully.')
            return redirect('dashboard')
    else:
        form = SignUpForm()

    return render(request, 'accounts/signup.html', {'form': form})


@login_required
def dashboard(request):
    user = request.user
    verified_users = User.objects.filter(is_verified=True).count()
    internal_roles = (User.Role.ADMIN, User.Role.MANAGER, User.Role.STAFF)
    metrics = {
        'total_users': User.objects.count(),
        'admins': User.objects.filter(role=User.Role.ADMIN).count(),
        'managers': User.objects.filter(role=User.Role.MANAGER).count(),
        'staff': User.objects.filter(role=User.Role.STAFF).count(),
        'customers': User.objects.filter(role=User.Role.CUSTOMER).count(),
        'verified_users': verified_users,
        'pending_users': User.objects.filter(is_verified=False).count(),
        'internal_users': User.objects.filter(role__in=internal_roles).count(),
    }

    context = {
        'metrics': metrics,
        'recent_users': User.objects.order_by('-date_joined')[:6],
        'role_label': user.get_role_display(),
        'access_lane': 'Privileged' if user.role in internal_roles or user.is_superuser else 'Self-service',
    }

    if user.is_admin_role:
        template = 'accounts/dashboards/admin.html'
    elif user.is_manager_role:
        template = 'accounts/dashboards/manager.html'
    elif user.is_staff_role:
        template = 'accounts/dashboards/staff.html'
    else:
        template = 'accounts/dashboards/customer.html'

    return render(request, template, context)


@login_required
def profile(request):
    if request.method == 'POST':
        form = UserUpdateForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated.')
            return redirect('profile')
    else:
        form = UserUpdateForm(instance=request.user)

    return render(request, 'accounts/profile.html', {'form': form})


def role_required(*roles):
    def decorator(view_func):
        @login_required
        def wrapper(request, *args, **kwargs):
            if request.user.is_superuser or request.user.role in roles:
                return view_func(request, *args, **kwargs)
            messages.error(request, 'You do not have permission to access that page.')
            return redirect('dashboard')

        return wrapper

    return decorator


@role_required(User.Role.ADMIN)
def user_management(request):
    users = User.objects.order_by('role', 'username')
    return render(request, 'accounts/user_management.html', {'users': users})

# Create your views here.
