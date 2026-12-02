from django import forms
from django.utils import timezone
from .models import Workshop

class WorkshopForm(forms.ModelForm):

    class Meta:
        model = Workshop

        fields = [
            'title',
            'description',
            'speaker_name',
            'speaker_email',
            'workshop_date',
            'venue',
            'start_time',
            'end_time',
            'seat_capacity'
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Enter workshop title'
            }),

            'description': forms.Textarea(attrs={
                'placeholder': 'Describe your workshop',
                'rows': 4
            }),

            'speaker_name': forms.TextInput(attrs={
                'placeholder': 'Enter speaker name'
            }),

            'speaker_email': forms.EmailInput(attrs={
                'placeholder': 'speaker@example.com'
            }),

            'workshop_date': forms.DateInput(attrs={
                'type': 'date'
            }),

            'start_time': forms.TimeInput(attrs={
                'type': 'time'
            }),

            'end_time': forms.TimeInput(attrs={
                'type': 'time'
            }),

            'seat_capacity': forms.NumberInput(attrs={
                'min': 1,
                'placeholder': 'Enter seat capacity'
            }),
        }

    def clean_workshop_date(self):
        date = self.cleaned_data['workshop_date']

        if date < timezone.localdate():
            raise forms.ValidationError(
                'Workshop date cannot be in the past.'
            )

        return date

    def clean(self):
        cleaned_data = super().clean()

        start = cleaned_data.get('start_time')
        end = cleaned_data.get('end_time')

        if start and end and end <= start:
            self.add_error(
                'end_time',
                'End time must be after start time.'
            )

        return cleaned_data


from django import forms
from django.utils import timezone
from .models import Workshop


class WorkshopRecordForm(forms.ModelForm):

    class Meta:
        model = Workshop

        fields = [
            'title',
            'speaker_name',
            'workshop_date',
            'venue',
            'seat_capacity',
            'description'
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Enter workshop title'
            }),

            'speaker_name': forms.TextInput(attrs={
                'placeholder': 'Enter speaker name'
            }),

            'workshop_date': forms.DateInput(attrs={
                'type': 'date'
            }),

            'venue': forms.TextInput(attrs={
                'placeholder': 'Enter workshop venue'
            }),

            'seat_capacity': forms.NumberInput(attrs={
                'min': 1,
                'placeholder': 'Enter seat limit'
            }),

            'description': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Enter workshop description'
            }),
        }

    def clean_workshop_date(self):
        date = self.cleaned_data['workshop_date']

        if date < timezone.localdate():
            raise forms.ValidationError(
                'Workshop date cannot be in the past.'
            )

        return date

from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from PIL import Image
from io import BytesIO
from .models import UserProfile


ALLOWED_FORMATS = {
    'jpg': 'JPEG',
    'jpeg': 'JPEG',
    'png': 'PNG',
    'webp': 'WEBP',
}

MAX_IMAGE_SIZE = 2 * 1024 * 1024


def validate_profile_image(image):

    extension = image.name.rsplit('.', 1)[-1].lower()

    if extension not in ALLOWED_FORMATS:
        raise forms.ValidationError(
            'Only JPG, JPEG, PNG and WEBP images are allowed.'
        )

    if image.size > MAX_IMAGE_SIZE:
        raise forms.ValidationError(
            'Image size must not exceed 2 MB.'
        )

    try:
        image_data = image.read()
        img = Image.open(BytesIO(image_data))

        if img.format != ALLOWED_FORMATS[extension]:
            raise forms.ValidationError(
                'Image content does not match its file extension.'
            )

        img.verify()

    except forms.ValidationError:
        raise

    except Exception:
        raise forms.ValidationError(
            'Please upload a valid image file.'
        )

    finally:
        image.seek(0)


class SignupForm(UserCreationForm):

    email = forms.EmailField(required=True)

    profile_image = forms.ImageField(
        required=True,
        validators=[validate_profile_image]
    )

    class Meta:
        model = User
        fields = [
            'username',
            'email',
            'password1',
            'password2',
            'profile_image'
        ]


class ProfileImageForm(forms.ModelForm):

    class Meta:
        model = UserProfile
        fields = ['image']

    def clean_image(self):
        image = self.cleaned_data.get('image')

        if image:
            validate_profile_image(image)

        return image
