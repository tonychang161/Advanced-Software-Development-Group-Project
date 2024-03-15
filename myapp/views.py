from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect

@login_required
def home(request):
    # Get the user's first name and last name
    user_first_name = request.user.first_name
    user_last_name = request.user.last_name
    username = request.user.username

    # Prepare the context
    context = {
        'user_first_name': user_first_name,
        'user_last_name': user_last_name,
        'username': username,
        'user_email': request.user.email,
        'is_admin': request.user.is_staff
    }

    return render(request, 'myapp/home.html', context)

def anonymous_home(request):
    if request.user.is_authenticated:
        return redirect('home')  # Redirect authenticated users to the main home page
    return render(request, 'anonymous_home.html')

# from django.contrib.auth import logout

# def custom_logout(request):
#     logout(request)
#     return render(request, "account/logout.html")

# from django.shortcuts import redirect

# def direct_google_login(request):
#     # Redirect to the 'socialaccount_signup' URL for Google
#     return redirect('socialaccount_signup', sociallogin='google')
