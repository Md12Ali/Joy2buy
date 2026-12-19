"""Keep the staff account's password in step with the hosting settings."""
import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = (
        "Set the password of DJANGO_SUPERUSER_USERNAME to "
        "DJANGO_SUPERUSER_PASSWORD. Run on every deploy, so a password "
        "changed in the hosting platform's settings takes effect."
    )

    def handle(self, *args, **options):
        username = os.environ.get("DJANGO_SUPERUSER_USERNAME", "").strip()
        password = os.environ.get("DJANGO_SUPERUSER_PASSWORD", "")
        if not (username and password):
            self.stdout.write("Superuser variables not set; nothing to do.")
            return
        user = get_user_model().objects.filter(username=username).first()
        if user is None:
            self.stdout.write(f"No account named {username!r}; skipping.")
            return
        if user.check_password(password):
            self.stdout.write("Superuser password already up to date.")
            return
        user.set_password(password)
        user.save(update_fields=["password"])
        self.stdout.write("Superuser password updated from the environment.")
