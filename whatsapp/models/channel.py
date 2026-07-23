from django.db import models

from core.models import BaseAuditModel


class WhatsAppChannel(BaseAuditModel):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    channel_name = models.CharField(
        max_length=255,
        unique=True
    )

    description = models.TextField(
        blank=True
    )

    is_active = models.BooleanField(
        default=True
    )

    class Meta:

        db_table = "whatsapp_channel"

        ordering = [
            "name"
        ]

    def __str__(self):

        return self.name
