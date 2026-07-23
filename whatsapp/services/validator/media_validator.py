from django.core.exceptions import ValidationError
from django.utils import timezone


class MediaValidator:

    @staticmethod
    def validate(post):

        if not post.publish_immediately:

            if post.scheduled_time is None:
                raise ValidationError(
                    "Scheduled Time is required."
                )

            if post.scheduled_time < timezone.now():

                raise ValidationError(
                    "Scheduled Time cannot be in the past."
                )
            