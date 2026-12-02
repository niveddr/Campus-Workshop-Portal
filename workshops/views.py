
from django.utils import timezone
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.core.paginator import Paginator

from .models import Workshop, UserProfile
from .forms import (
    WorkshopForm,
    WorkshopRecordForm,
    SignupForm,
    ProfileImageForm
)


# HOME PAGE

def home(request):

    featured_workshops = Workshop.objects.filter(
        status='approved',
        workshop_date__gte=timezone.localdate()
    ).order_by('workshop_date')[:3]

    return render(request, 'workshops/home.html', {
        'featured_workshops': featured_workshops
    })



# ADMIN PERMISSION
def admin_required(view_func):
    return user_passes_test(
        lambda user: user.is_staff,
        login_url='user_login'
    )(view_func)


# USER WORKSHOP CATALOG
@login_required
def workshop_list(request):

    workshops = Workshop.objects.filter(
        status='approved',
        workshop_date__gte=timezone.localdate()
    ).order_by('workshop_date')

    paginator = Paginator(workshops, 1)

    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'workshops/workshop_list.html', {
        'page_obj': page_obj,
        'workshops': page_obj.object_list
    })


# USER SUBMITS PROPOSAL
@login_required
def proposal(request):

    if request.method == 'POST':

        form = WorkshopForm(request.POST)

        if form.is_valid():

            workshop = form.save(commit=False)

            workshop.submitted_by = request.user
            workshop.status = 'pending'

            workshop.save()

            messages.success(
                request,
                'Your proposal has been submitted and is waiting for admin approval.'
            )

            return redirect('proposal_success')

    else:
        form = WorkshopForm()

    return render(request, 'workshops/proposal.html', {
        'form': form,
        'page_heading': 'Submit Your Workshop Proposal',
        'intro': 'Submit your technical workshop or seminar for approval.',
        'proposal_open': True
    })


# PROPOSAL SUCCESS PAGE
@login_required
def proposal_success(request):

    return render(request, 'workshops/success.html', {
        'message': 'Your proposal has been submitted successfully and is pending approval.'
    })


# ADMIN - CREATE WORKSHOP
@login_required
@admin_required
def workshop_create(request):

    if request.method == 'POST':

        form = WorkshopRecordForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(request, 'Workshop added successfully.')

            return redirect('workshop_list')

    else:
        form = WorkshopRecordForm()

    return render(request, 'workshops/workshop_form.html', {
        'form': form,
        'heading': 'Add New Workshop'
    })


# ADMIN - UPDATE WORKSHOP
@login_required
@admin_required
def workshop_update(request, id):

    workshop = get_object_or_404(Workshop, id=id)

    if request.method == 'POST':

        form = WorkshopRecordForm(
            request.POST,
            instance=workshop
        )

        if form.is_valid():

            form.save()

            messages.success(request, 'Workshop updated successfully.')

            return redirect('workshop_list')

    else:
        form = WorkshopRecordForm(instance=workshop)

    return render(request, 'workshops/workshop_form.html', {
        'form': form,
        'heading': 'Update Workshop'
    })


# ADMIN - DELETE WORKSHOP
@login_required
@admin_required
def workshop_delete(request, id):

    workshop = get_object_or_404(Workshop, id=id)

    if request.method == 'POST':

        workshop.delete()

        messages.success(request, 'Workshop deleted successfully.')

        return redirect('workshop_list')

    return render(request, 'workshops/workshop_confirm_delete.html', {
        'workshop': workshop
    })


# SIGNUP
def signup_view(request):

    if request.user.is_authenticated:
        return redirect('workshop_list')

    if request.method == 'POST':

        form = SignupForm(request.POST, request.FILES)

        if form.is_valid():

            user = form.save()

            UserProfile.objects.create(
                user=user,
                image=form.cleaned_data['profile_image']
            )

            messages.success(
                request,
                'Account created successfully! Please login.'
            )

            return redirect('user_login')

    else:
        form = SignupForm()

    return render(request, 'workshops/signup.html', {
        'form': form
    })


# LOGIN
def login_view(request):

    if request.user.is_authenticated:
        return redirect('workshop_list')

    if request.method == 'POST':

        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            return redirect('workshop_list')

    else:
        form = AuthenticationForm()

    return render(request, 'workshops/login.html', {
        'form': form
    })


# LOGOUT
@login_required
def logout_view(request):

    if request.method == 'POST':

        logout(request)

        return redirect('user_login')

    return redirect('workshop_list')


# PROFILE
@login_required
def profile(request):

    user_profile = get_object_or_404(
        UserProfile,
        user=request.user
    )

    if request.method == 'POST':

        form = ProfileImageForm(
            request.POST,
            request.FILES,
            instance=user_profile
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Profile image updated successfully!'
            )

            return redirect('profile')

    else:
        form = ProfileImageForm(instance=user_profile)

    return render(request, 'workshops/profile.html', {
        'form': form,
        'user_profile': user_profile
    })
