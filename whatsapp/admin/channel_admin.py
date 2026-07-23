from django.contrib import admin

from whatsapp.models import WhatsAppChannel


@admin.register(WhatsAppChannel)
class WhatsAppChannelAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
        "channel_name",
        "is_active",
        "created_at",
    )

    search_fields = (
        "name",
        "channel_name",
    )
