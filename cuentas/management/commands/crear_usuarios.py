from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

CUENTAS = [("usuario1", "Clave-Prueba-1"), ("usuario2", "Clave-Prueba-2")]


class Command(BaseCommand):
    help = "Crea las dos cuentas de prueba"

    def handle(self, *args, **options):
        for nombre, clave in CUENTAS:
            if User.objects.filter(username=nombre).exists():
                self.stdout.write(f"{nombre} ya existe")
            else:
                User.objects.create_user(nombre, password=clave)
                self.stdout.write(f"{nombre} creado")
