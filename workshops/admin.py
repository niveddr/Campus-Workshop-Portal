
from django.contrib import admin
from django.utils import timezone
from django.contrib import messages

from .models import Workshop, UserProfile


@admin.register(Workshop)
class WorkshopAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'speaker_name',
        'workshop_date',
        'venue',
        'seat_capacity',
        'status',
        'submitted_by'
    )

    list_filter = (
        'status',
        'workshop_date'
    )

    search_fields = (
        'title',
        'speaker_name',
        'speaker_email'
    )

    list_editable = ('status',)

    actions = [
        'approve_proposals',
        'reject_proposals'
    ]

    @admin.action(description='Accept selected proposals')
    def approve_proposals(self, request, queryset):

        updated = queryset.update(status='approved')

        self.message_user(
            request,
            f'{updated} workshop(s) approved successfully.',
            messages.SUCCESS
        )

    @admin.action(description='Reject selected proposals')
    def reject_proposals(self, request, queryset):

        updated = queryset.update(status='rejected')

        self.message_user(
            request,
            f'{updated} workshop(s) rejected.',
            messages.WARNING
        )


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):

    list_display = ('user', 'image')
