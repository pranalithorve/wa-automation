from django.contrib import admin

from whatsapp.models import MediaPost
from whatsapp.services.validator.media_validator import (
    MediaValidator,
)
from whatsapp.services.publisher.publish_service import PublishService

@admin.register(MediaPost)
class MediaPostAdmin(admin.ModelAdmin):

    list_display = (
    "id",
    "title",
    "channel",
    "status",
    "priority",
    "retry_count",
    "scheduled_time",
    "published_at",
    )
    list_editable = (
        "priority",
    )
    date_hierarchy = "scheduled_time"

    list_filter = (
        "status",
        "priority",
        "channel",
    )

    search_fields = (
        "title",
        "caption",
    )

    readonly_fields = (
        "published_at",
        "retry_count",
        "error_message",
        "created_at",
        "updated_at",
        "created_by",
        "modified_by",
    )

    exclude = (
        "status",
    )

    actions = [
    "publish_selected_posts",
    ]

    def save_model(
        self,
        request,
        obj,
        form,
        change,
    ):

        if not obj.pk:
            obj.created_by = request.user

        obj.modified_by = request.user
        if obj.publish_immediately:
            obj.status = MediaPost.Status.PENDING
        else:
            obj.status = MediaPost.Status.SCHEDULED

        MediaValidator.validate(obj)
        super().save_model(
            request,
            obj,
            form,
            change,
        )

    @admin.action(description="Publish selected posts")
    def publish_selected_posts(
        self,
        request,
        queryset,
    ):
        service = PublishService()

        count = 0

        for post in queryset:
            service.publish_post(post)
            count += 1

        self.message_user(
            request,
            f"{count} post(s) published.",
        )
