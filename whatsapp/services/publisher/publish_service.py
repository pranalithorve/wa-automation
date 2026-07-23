from django.utils import timezone

from whatsapp.models import MediaPost
from whatsapp.utils.logger import logger
from django.db.models import Q
from django.utils import timezone
from whatsapp.services.media.image_service import ImageService
from whatsapp.services.browser.playwright_service import PlaywrightService
from config.settings import PUBLISH_WINDOW



class PublishService:

    def publish_pending_posts(self):

        current_time = timezone.now()

        posts = MediaPost.objects.filter(
            Q(
                status=MediaPost.Status.PENDING,
                publish_immediately=True,
            )
            |
            Q(
                status=MediaPost.Status.SCHEDULED,
                scheduled_time__lte=current_time
            )
        ).order_by(
            "priority",
            "scheduled_time",
            "created_at",
        )
        posts = posts.filter(
            retry_count__lt=3
        )
        posts = posts.filter(
            channel__is_active=True
        )
        if not posts.exists():
            logger.info("No pending posts found.")
            return

        logger.info(
            f"{posts.count()} pending post(s) found."
        )

        for post in posts:

            self.publish_post(post)

    def publish_post(self, post):
        if post.status == MediaPost.Status.PUBLISHED:
            logger.info(
                f"{post.title} already published."
            )
            return
        image_service = ImageService()

        browser = PlaywrightService()
        logger.info(
            f"Publishing : {post.title}"
        )

        try:

            # Playwright call will be added later
            success = browser.publish_image(
                channel_name=post.channel.channel_name,
                image_path=post.image.path,
                caption=post.caption,
            )

            if success:

                image_service.move_to_published(post)

                post.status = MediaPost.Status.PUBLISHED

                post.published_at = timezone.now()

                post.error_message = ""

                post.save()

            else:

                raise Exception("Publishing failed")

        except Exception as ex:
            image_service.move_to_failed(post)

            post.status = MediaPost.Status.FAILED

            post.retry_count += 1

            if post.retry_count >= 3:
                logger.error(
                    f"{post.title} exceeded retry limit."
                )

            post.error_message = str(ex)

            post.save()

            logger.exception(ex)


    def dry_run(self):

        current_time = timezone.now()

        posts = MediaPost.objects.filter(
            Q(
                status=MediaPost.Status.PENDING,
                publish_immediately=True,
            )
            |
            Q(
                status=MediaPost.Status.SCHEDULED,
                scheduled_time__lte=current_time,
            )
        ).order_by(
            "priority",
            "scheduled_time",
            "created_at",
        )

        logger.info("========== DRY RUN ==========")

        if not posts.exists():
            logger.info("No posts are ready for publishing.")
            return

        logger.info(f"{posts.count()} post(s) ready for publishing.")

        for post in posts:
            logger.info(
                f"[READY] {post.title} | "
                f"{post.channel.name} | "
                f"{post.scheduled_time}"
            )

        logger.info("Dry run completed. Nothing was published.")


    def get_statistics(self):
        return {

            "pending": MediaPost.objects.filter(
                status=MediaPost.Status.PENDING
            ).count(),

            "scheduled": MediaPost.objects.filter(
                status=MediaPost.Status.SCHEDULED
            ).count(),

            "published": MediaPost.objects.filter(
                status=MediaPost.Status.PUBLISHED
            ).count(),

            "failed": MediaPost.objects.filter(
                status=MediaPost.Status.FAILED
            ).count(),
        }