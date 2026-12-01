
import os
import re

from django.contrib.auth import get_user_model
from django.core.management import BaseCommand, call_command, CommandError
from django.db import transaction


DEMO_USERS = [
    {
        "username_env": "EVAL_ADMIN_USERNAME",
        "password_env": "EVAL_ADMIN_PASSWORD",
        "role": "admin",
    },
    {
        "username_env": "EVAL_AUDITOR_USERNAME",
        "password_env": "EVAL_AUDITOR_PASSWORD",
        "role": "auditor",
    },
    {
        "username_env": "EVAL_TECHNICIAN_USERNAME",
        "password_env": "EVAL_TECHNICIAN_PASSWORD",
        "role": "technician",
    },
]


class Command(BaseCommand):
    help = (
        "Create or update demo accounts and seed warehouse, "
        "shuttle and dashboard data."
    )

    def handle(self, *args, **options):
        User = get_user_model()
        prepared_users = []

        # Validate all credentials before changing the database.
        for config in DEMO_USERS:
            username = os.environ.get(config["username_env"], "").strip()
            password = os.environ.get(config["password_env"], "")

            if not username:
                raise CommandError(
                    f"Missing environment variable: {config['username_env']}"
                )

            if not password:
                raise CommandError(
                    f"Missing environment variable: {config['password_env']}"
                )

            if not 12 <= len(password) <= 128:
                raise CommandError(
                    f"{config['password_env']} must contain "
                    "between 12 and 128 characters."
                )

            if re.search(r"\s", password):
                raise CommandError(
                    f"{config['password_env']} must not contain whitespace."
                )

            prepared_users.append({
                "username": username,
                "password": password,
                "role": config["role"],
            })

        usernames = [item["username"] for item in prepared_users]
        if len(set(usernames)) != len(usernames):
            raise CommandError(
                "The three demo usernames must be different."
            )

        with transaction.atomic():
            for item in prepared_users:
                user, created = User.objects.get_or_create(
                    username=item["username"],
                    defaults={
                        "email": f"{item['username']}@example.invalid",
                        "role": item["role"],
                        "is_active": True,
                    },
                )

                user.role = item["role"]
                user.is_active = True

                if not user.email:
                    user.email = f"{item['username']}@example.invalid"

                user.set_password(item["password"])
                user.save()

                action = "Created" if created else "Updated"
                self.stdout.write(
                    self.style.SUCCESS(
                        f"{action} demo account: "
                        f"{item['username']} ({item['role']})"
                    )
                )

        # These existing commands are designed to be idempotent.
        call_command("seed_locations")
        call_command("seed_shuttle")
        call_command("seed_dashboard")

        self.stdout.write(
            self.style.SUCCESS("Demo setup completed successfully.")
        )
