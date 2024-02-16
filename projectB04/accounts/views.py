from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def index(request):
    # Determine if the user is an admin
    is_admin = request.user.is_superuser
    # Render different templates based on user type
    if is_admin:
        return render(request, 'admin_home.html', {'user': request.user})
    else:
        return render(request, 'user_home.html', {'user': request.user})
