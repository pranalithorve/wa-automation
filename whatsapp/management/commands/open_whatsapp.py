from django.core.management.base import BaseCommand

from whatsapp.services.browser.playwright_service import PlaywrightService


class Command(BaseCommand):

    help = "Open WhatsApp Web"

    def handle(self, *args, **kwargs):

        browser = PlaywrightService()

        page = browser.start()

        page.goto(
            "https://web.whatsapp.com"
        )

        print("=" * 50)
        print("Scan QR Code if required.")
        print("Wait until WhatsApp loads.")
        print("Press ENTER here after login.")
        print("=" * 50)

        input()

        browser.stop()
