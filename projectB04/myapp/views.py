from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def home(request):
    # Get the user's first name and last name
    user_first_name = request.user.first_name
    user_last_name = request.user.last_name

    # Prepare the context
    context = {
        'user_first_name': user_first_name,
        'user_last_name': user_last_name,
        'user_email': request.user.email,
        'is_admin': request.user.is_staff
    }

    return render(request, 'myapp/home.html', context)

from django.contrib.auth import logout

def custom_logout(request):
    logout(request)
    # Render your custom logout page
    return render(request, "account/logout.html")