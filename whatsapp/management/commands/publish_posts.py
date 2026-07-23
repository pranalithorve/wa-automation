from django.core.management.base import BaseCommand

from whatsapp.services.publisher.publish_service import PublishService


class Command(BaseCommand):

    help = "Publish pending WhatsApp posts"

    def add_arguments(self, parser):
        parser.add_argument(
            "--dry-run",
            action="store_true",
            help="Preview posts without publishing.",
        )

    def handle(self, *args, **options):

        service = PublishService()

        if options["dry_run"]:
            service.dry_run()
        else:
            service.publish_pending_posts()

        self.stdout.write(
            self.style.SUCCESS(
                "Command completed successfully."
            )
        )

        