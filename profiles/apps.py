from django.apps import AppConfig
from django.db.models.signals import post_migrate


def sync_superuser_password(sender, **kwargs):
    """After migrations, apply DJANGO_SUPERUSER_PASSWORD to the staff account.

    Render's build command runs `migrate` on every deploy, so this makes a
    password changed in Render's settings take effect on the next deploy,
    whichever build command the service uses.
    """
    import os

    from django.core.management import call_command

    if os.environ.get("DJANGO_SUPERUSER_USERNAME") and os.environ.get(
            "DJANGO_SUPERUSER_PASSWORD"):
        call_command("sync_superuser_password")


class ProfilesConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "profiles"

    def ready(self):
        # Connect the handler that gives every new user a profile.
        from . import signals  # noqa: F401
        post_migrate.connect(sync_superuser_password, sender=self)
