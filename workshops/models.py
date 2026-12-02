from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from django.core.exceptions import ValidationError
from django.utils import timezone


class Workshop(models.Model):

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]

    title = models.CharField(max_length=150)
    description = models.TextField()
    speaker_name = models.CharField(max_length=100)
    speaker_email = models.EmailField(blank=True, default='')
    workshop_date = models.DateField()
    venue = models.CharField(max_length=200, default='')
    start_time = models.TimeField(null=True, blank=True)
    end_time = models.TimeField(null=True, blank=True)

    seat_capacity = models.PositiveIntegerField(
        validators=[MinValueValidator(1)]
    )

    # Proposal approval system
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='approved'
    )

    submitted_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='workshop_proposals'
    )

    def clean(self):
        super().clean()

        if self.workshop_date and self.workshop_date < timezone.localdate():
            raise ValidationError({
                'workshop_date': 'Workshop date cannot be in the past.'
            })

        if self.start_time and self.end_time:
            if self.end_time <= self.start_time:
                raise ValidationError({
                    'end_time': 'End time must be after start time.'
                })

    def __str__(self):
        return self.title


class UserProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    image = models.ImageField(
        upload_to='profile_images/'
    )

    def __str__(self):
        return self.user.username


from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    image = models.ImageField(
        upload_to='profile_images/'
    )

    def __str__(self):
        return self.user.username
