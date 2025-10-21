# accounts/management/commands/backfill_profiles.py
from django.core.management.base import BaseCommand
from accounts.models import User, Profile


class Command(BaseCommand):
    help = "Cria Profile para usuários que ainda não possuem"

    def handle(self, *args, **options):
        created = 0
        for u in User.objects.all():
            Profile.objects.get_or_create(user=u)
            created += 1
        self.stdout.write(
            self.style.SUCCESS(f"Profiles verificados/criados para {created} usuários.")
        )
