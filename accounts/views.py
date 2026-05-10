from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Profile
from django.contrib import messages

@login_required
def profile_view(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        # Simple profile update logic
        profile.phone_number = request.POST.get('phone_number')
        profile.address = request.POST.get('address')
        profile.city = request.POST.get('city')
        profile.country = request.POST.get('country')
        profile.zip_code = request.POST.get('zip_code')
        if request.FILES.get('image'):
            profile.image = request.FILES.get('image')
        profile.save()
        messages.success(request, "Profile updated successfully.")
        return redirect('accounts:profile')
    
    return render(request, 'accounts/profile.html', {'profile': profile})
