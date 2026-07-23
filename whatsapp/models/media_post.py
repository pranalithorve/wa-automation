from django.db import models

from core.models import BaseAuditModel

from .channel import WhatsAppChannel


class MediaPost(BaseAuditModel):

    class Status(models.TextChoices):

        PENDING = "PENDING", "Pending"

        SCHEDULED = "SCHEDULED", "Scheduled"

        PUBLISHED = "PUBLISHED", "Published"

        FAILED = "FAILED", "Failed"

        RETRYING = "RETRYING", "Retrying"

    class Priority(models.TextChoices):

        LOW = "LOW", "Low"

        NORMAL = "NORMAL", "Normal"

        HIGH = "HIGH", "High"

    channel = models.ForeignKey(
        WhatsAppChannel,
        on_delete=models.CASCADE,
        related_name="posts"
    )

    title = models.CharField(
        max_length=255
    )

    image = models.ImageField(
        upload_to="pending/"
    )

    caption = models.TextField(
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )

    priority = models.CharField(
        max_length=20,
        choices=Priority.choices,
        default=Priority.NORMAL
    )

    publish_immediately = models.BooleanField(
        default=False
    )

    scheduled_time = models.DateTimeField(
        blank=True,
        null=True
    )

    published_at = models.DateTimeField(
        blank=True,
        null=True
    )

    retry_count = models.PositiveIntegerField(
        default=0
    )

    error_message = models.TextField(
        blank=True
    )

    class Meta:
        db_table = "media_post"
        constraints = [
            models.UniqueConstraint(
                fields=[
                    "channel",
                    "title",
                    "scheduled_time",
                ],
                name="unique_channel_title_schedule",
            ),
        ]
        ordering = [
            "-created_at"
        ]
        indexes = [
            models.Index(
                fields=[
                    "status",
                ]
            ),
            models.Index(
                fields=[
                    "scheduled_time",
                ]
            ),
            models.Index(
                fields=[
                    "priority",
                ]
            ),
        ]

    def __str__(self):
        return self.title
